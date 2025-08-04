from functools import total_ordering
# using total_ordering to aviod code duplication
@total_ordering
class Version:
    def __init__(self, version:str):
        parts = version.split("-", 1)
        main_version = parts[0].split('.')
        if len(main_version) != 3:
            # this line of code checks if the version format is correct
            # and we don't need to check the positivity of the number because with data like "-1.0.3" the split will give an error in any case
            raise ValueError("The version must be in the format major.minor.patch, and the numbers must be greater than or equal to 0.")
        
        try:
            self.major, self.minor, self.patch = map(int, main_version)
        except ValueError:
            raise ValueError("Version components should be numbers")
            

        self.prerelease: str = parts[1] if len(parts) > 1 else ""
        self.prerelease_parts: list[str] = self.prerelease.split(".") if self.prerelease else []


    def __eq__(self, other) -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        return(self.major, self.minor, self.patch, self.prerelease) == (other.major, other.minor, other.patch, other.prerelease)


    def __lt__(self, other) -> bool:
        if not isinstance(other, Version):
            return NotImplemented
        
        if (self.major, self.minor, self.patch) != (other.major, other.minor, other.patch):
            return (self.major, self.minor, self.patch) < (other.major, other.minor, other.patch)
        
        if not self.prerelease and not other.prerelease:
            return False
        if self.prerelease and not other.prerelease:
            return True
        if not self.prerelease and other.prerelease:
            return False
        
        for self_prerelease, other_prerelease in zip(self.prerelease_parts, other.prerelease_parts):
            self_digit = self_prerelease.isdigit()
            other_digit = other_prerelease.isdigit()
            if self_digit and not other_digit:
                return True
            if not self_digit and other_digit:
                return False
            
            if self_digit and other_digit:
                if int(self_prerelease) != int(other_prerelease):
                    return int(self_prerelease) < int(other_prerelease)
            
            else:
                if self_prerelease != other_prerelease:
                    return self_prerelease < other_prerelease
        
        
        return len(self.prerelease_parts) < len(other.prerelease_parts)

        
def main():
    to_test = [
        ("1.2.0", "2.0.0"),
        ("1.0.0", "1.42.0"),
        ("1.2.0", "1.2.42"),
        ("1.1.0-alpha", "1.2.0-alpha.1"),
        ("1.0.1", "1.0.10-alpha.beta"),
        ("1.0.0-rc.1", "1.0.0"),
        ("1.0.0-alpha", "1.0.0-beta"),  #added some testcases to check prereleases
        ("1.0.0-alpha.1", "1.0.0-alpha.2"), 
        ("1.0.0-alpha", "1.0.0-alpha.1"),
    ]

    for left, right in to_test:
        assert Version(left) < Version(right), "le failed"
        assert Version(right) > Version(left), "ge failed"
        assert Version(right) != Version(left), "neq failed"


if __name__ == "__main__":
    main()