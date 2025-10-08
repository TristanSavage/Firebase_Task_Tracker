
# Class to create Task objects with names, durations, and priority values
class Task:
    def __init__(self, name, duration=60, priority=5) -> None:
        self.name = name            # Document ID
        self.duration = duration    # Document field
        self.priority = priority    # Document field

    def to_dict(self):  # Return document fields in the form of a dictionary
        return dict(Duration = self.duration,
                    Priority = self.priority)

    def __repr__(self) -> str:  # Display object attributes in string format
        return f"Task(\
                name={self.name},\
                duration={self.duration},\
                priority={self.priority}\
            )"
            
            