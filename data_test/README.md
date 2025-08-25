# Test Data Module

This module provides a structured way to manage test data for automation scenarios involving 
multiple countries and user types.

## Structure

- `dynamic_data.py`: Generates dynamic values like unique email addresses.
- `country_profiles.py`: Contains address data for supported countries.
- `user_types.py`: Defines different user types for testing.
- `user_factory.py`: Combines country and user type data to create complete user profiles.

## Usage Example

```python
from test_data.user_factory import TestUserFactory
from test_data.country_profiles import CountryProfile
from test_data.user_types import UserType

user = TestUserFactory.create_user(CountryProfile.CANADA, UserType.STANDARD)
print(user)
