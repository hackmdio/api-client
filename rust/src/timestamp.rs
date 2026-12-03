use chrono::{DateTime, TimeZone, Utc};
use serde::{de, Deserialize, Deserializer, Serialize, Serializer};
use std::{fmt, ops};

/// A HackMD timestamp.
///
/// The API encodes timestamps as Unix epoch **milliseconds** (sometimes with a
/// fractional part). `Timestamp` (de)serializes that representation and
/// dereferences to [`chrono::DateTime<Utc>`].
///
/// ```
/// use hackmd_api::Timestamp;
///
/// let ts: Timestamp = serde_json::from_str("1710000000000.4").unwrap();
/// assert_eq!(ts.timestamp_millis(), 1_710_000_000_000);
/// assert_eq!(serde_json::to_string(&ts).unwrap(), "1710000000000");
/// ```
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub struct Timestamp(pub DateTime<Utc>);

impl Timestamp {
    /// Builds a timestamp from Unix epoch milliseconds.
    pub fn from_millis(millis: i64) -> Option<Self> {
        Utc.timestamp_millis_opt(millis).single().map(Self)
    }

    /// Returns the wrapped [`DateTime<Utc>`].
    pub fn into_inner(self) -> DateTime<Utc> {
        self.0
    }
}

impl ops::Deref for Timestamp {
    type Target = DateTime<Utc>;

    fn deref(&self) -> &Self::Target {
        &self.0
    }
}

impl From<DateTime<Utc>> for Timestamp {
    fn from(value: DateTime<Utc>) -> Self {
        Self(value)
    }
}

impl From<Timestamp> for DateTime<Utc> {
    fn from(value: Timestamp) -> Self {
        value.0
    }
}

impl fmt::Display for Timestamp {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        self.0.fmt(f)
    }
}

impl Serialize for Timestamp {
    fn serialize<S: Serializer>(&self, serializer: S) -> Result<S::Ok, S::Error> {
        serializer.serialize_i64(self.0.timestamp_millis())
    }
}

impl<'de> Deserialize<'de> for Timestamp {
    fn deserialize<D: Deserializer<'de>>(deserializer: D) -> Result<Self, D::Error> {
        let value = f64::deserialize(deserializer)?;
        if !value.is_finite() {
            return Err(de::Error::custom("timestamp must be finite"));
        }
        Self::from_millis(value.round() as i64)
            .ok_or_else(|| de::Error::custom("timestamp is out of range"))
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn deserializes_integer_and_fractional_milliseconds() {
        let a: Timestamp = serde_json::from_str("1710000000000").unwrap();
        let b: Timestamp = serde_json::from_str("1710000000000.4").unwrap();
        assert_eq!(a, b);
        assert_eq!(a.timestamp_millis(), 1_710_000_000_000);
    }

    #[test]
    fn rejects_out_of_range_values() {
        assert!(serde_json::from_str::<Timestamp>("1e300").is_err());
    }

    #[test]
    fn round_trips_as_milliseconds() {
        let ts = Timestamp::from_millis(1_710_000_000_123).unwrap();
        let json = serde_json::to_string(&ts).unwrap();
        assert_eq!(json, "1710000000123");
        assert_eq!(serde_json::from_str::<Timestamp>(&json).unwrap(), ts);
    }
}
