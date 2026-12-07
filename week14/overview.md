# Week 14: Robotics Capstone Project

## Overview

Welcome to Week 14 - the culmination of your Python journey! This week you'll complete and present your virtual robot capstone project that demonstrates everything you've learned.

## Watch: Capstone: Putting It Together

:::{iframe} https://tdbowman.github.io/426python.github.io/videos/week14.html
:width: 100%
:label: week14-animation

**Week 14 animation (0:55).** One small robot program that uses every block of the course. Watch the code on the left, and what Python stores and prints on the right. Pause anytime.
:::

:::{dropdown} Text version of the animation
**Block 3: objects**

- Line 1: a Robot object (Week 12) in the Week 13 grid world, with its own row, col, and heading.

**Block 2: data**

- A list (Week 6) records why the robot did each thing. Each entry is an f-string (Week 3) with the tick number.

**Block 1–2: logic**

- A for loop (Week 5) with if/else decisions (Week 2): the sense-decide-act cycle from Week 13.

**Run it**

- Tick 0: clear, so move, and log the reason.
- Tick 1: clear again.
- Tick 2: a shelf ahead. Turn right, and record that it was blocked.
- Tick 3: move.
- Tick 4: move onto the goal. On tick 5, `at_goal()` is True and the loop breaks.

**Block 3: files**

- Finally, save the log to a file (Week 9). `"\n".join()` puts each reason on its own line. Now anyone can see what the robot did, and why.

**Key idea:** Your capstone is every week, working together. Objects hold the robot's state, loops and if/else make its decisions, lists remember why, and files keep a record you can read later. A robot that explains itself is easier to debug and to trust.
:::

## Learning Objectives

- Complete a comprehensive robotics simulation project
- Demonstrate mastery of course concepts
- Plan routes with breadth-first search and A* (required for LIS 826)
- Present your work professionally
- Reflect on your learning journey
- Plan next steps in programming

## Reading: Who Does Your Code Serve?

Before you finish your capstone, read [Who Does Your Code Serve? Python, Equity, and Justice](code-and-society.md). It uses the Python you already know (strings, lists, dictionaries, `if` statements, and files) to show how programs decide who fits, hide gaps behind averages, and remember more about people than they need to. Then apply its checklist to your own robot.

**Also this week:** [Path Planning: Breadth-First Search and A*](path-planning.ipynb) shows how to plan a whole route before moving, and how to plug a planner into your robot. Graduate students need it for the capstone.

## Capstone Project: Virtual Robot Challenge

### Project Prompt

> **Design and implement a Python-controlled virtual robot that operates in a simulated environment and performs a meaningful task using principles from programming, data structures, systems integration, and autonomous behavior.**

---

## 🤖 Project Options

Choose ONE of the following project types:

### Option 1: Autonomous Library Robot 📚 (Perfect for LIS students!)
**Task:** Navigate a library, locate books, avoid obstacles

**Features:**
- Navigate library floor grid
- Find books on virtual shelves
- Avoid obstacles (tables, patrons, walls)
- Respond to "search queries"
- Log all actions to file
- Return to home base

**Technical Requirements:**
- Grid-based navigation
- Path planning algorithm
- Collision detection
- File I/O for logging
- Search functionality

---

### Option 2: Emergency Response Navigator 🚑
**Task:** Find exits in emergency situations

**Features:**
- Navigate building layout
- Find shortest path to exits
- Prioritize escape routes
- Handle blocked paths
- Make decisions under constraints
- Report status continuously

**Technical Requirements:**
- Pathfinding algorithm
- Priority system
- Dynamic replanning
- Status reporting

---

### Option 3: AI-Guided Exploration Robot 🧭
**Task:** Explore unknown territory and map it

**Features:**
- Autonomous exploration
- Map unknown environment
- Use decision algorithm to choose paths
- Adapt behavior based on findings
- Learn from experience
- Generate map visualization

**Technical Requirements:**
- Exploration strategy
- Mapping data structure
- Decision-making logic
- Data visualization

---

### Option 4: Ethics-Aware Robot 🧠
**Task:** Make decisions with ethical considerations

**Features:**
- Encounter ethical dilemmas
- Explain decision reasoning
- Demonstrate fairness considerations
- Log all decisions and reasons
- Handle conflicting priorities
- Report on ethical trade-offs

**Technical Requirements:**
- Decision framework
- Logging with reasoning
- Priority system
- Explanation generation

---

## 📋 Technical Requirements

### Undergraduate (INF 426)

**Required:**
- ✅ Working robot navigation (move, turn, sense)
- ✅ OOP design (Robot class and methods)
- ✅ Grid-based environment
- ✅ Obstacle detection and avoidance
- ✅ Goal-seeking behavior
- ✅ Code documentation (comments, docstrings)

**Optional (for extra credit):**
- File I/O for logging
- Data visualization
- AI/ML component
- Advanced pathfinding (see [Path Planning](path-planning.ipynb))

### Graduate (LIS 826)

**Required (all UG requirements plus):**
- ✅ Advanced algorithms (A*, Dijkstra, or similar)
- ✅ Data persistence (save/load robot state)
- ✅ Comprehensive error handling
- ✅ Professional documentation
- ✅ Theoretical analysis in reflection

**Optional (for exceptional work):**
- Machine learning integration
- Multi-robot coordination
- Real-time visualization
- Web interface

---

## 📦 Deliverables

```{note}
You may work **alone or with one partner**. If you work with a partner, your notebook must say who did each step and what your own contribution was.
```

### 1. Jupyter Notebook (your code)
**File:** `LastName_FirstName_RoboticsCapstone.ipynb`

**Must include:**
- Well-organized, readable code
- OOP design (a `Robot` class with methods for movement, sensing, and decision-making)
- A grid-based environment with obstacles, collision detection, and goal-seeking
- A sense-think-act loop that runs on its own
- Comprehensive docstrings and comments that explain *why*
- Markdown cells explaining your design decisions and the problems you hit
- A demonstration of the robot in action (run all cells top to bottom)

**Code Quality Checklist:**
- [ ] Follows PEP 8 style guidelines
- [ ] All functions have docstrings
- [ ] Variables have descriptive names
- [ ] No hardcoded magic numbers
- [ ] Error handling included
- [ ] Every cell runs without errors, in order

```{tip}
Graduate students need a planning algorithm such as A* or Dijkstra. [Path Planning: Breadth-First Search and A*](path-planning.ipynb) teaches both and shows how to plug a planner into your robot.
```

---

### 2. Bonus: Demo Video (2-3 minutes)
**File:** `demo_video.mp4` (or link to YouTube/Vimeo). Optional, for bonus points.

**Show:**
- Robot in action
- Key features demonstrated
- Problem-solving in action
- Decision-making process
- Brief code walkthrough

**Tips:**
- Screen record your code running
- Add voice narration explaining what's happening
- Show 2-3 different scenarios
- Keep it concise and focused

---

### 3. README Documentation
**Where:** a Markdown cell at the top of your notebook, or a separate `README.md`

**Must include:**
- Project title and description
- What problem does the robot solve?
- How to run the program
- Required dependencies
- Example usage
- Features implemented
- Known limitations
- Your name and date

**Template provided in textbook**

---

### 4. Reflection
**File:** `reflection.pdf` or `.docx` (brief; graduate students: 2-3 pages)

**Must address:**

**For Undergraduates:**
- What did you learn through this project?
- What was most challenging?
- How did you solve problems?
- How does this connect to concepts from the course?
- What would you improve with more time?

**For Graduates (add):**
- How does this relate to information science?
- What are the ethical implications?
- How could this be applied in libraries/information settings?
- What theoretical frameworks connect?

---

## 🎯 Grading Rubric

| Category | UG Points | Grad Points | Criteria |
|----------|-----------|-------------|----------|
| **Functionality** | 30 | 25 | Robot works as intended |
| **OOP Design** | 20 | 20 | Proper use of classes/methods |
| **Robotics Concepts** | 20 | 15 | Demonstrates sense-think-act |
| **Code Quality** | 10 | 15 | Clean, documented code |
| **Documentation** | 10 | 10 | README and comments |
| **Presentation** | 10 | 10 | Demo video quality |
| **Reflection** | - | 5 | Theoretical depth (grad only) |
| **Total** | **100** | **100** | |

**Bonus Points (+10 max):**
- Exceptional features
- Creative approach
- Advanced algorithms
- Outstanding presentation
- Publication-worthy work

---

## 📅 Timeline

| When | What |
|---|---|
| Week 13 | Finalize your project choice and design plan |
| Week 14 (Monday class) | Core functionality working; **5-minute demo in class** (in the room or on Zoom), then Q&A. Last class meeting. |
| Week 15, Wednesday | Final testing; finish your reflection |
| Week 15, Friday | **Capstone due**: notebook and reflection (plus the optional demo video) |

Exact dates are in Canvas.

---

## 💡 Tips for Success

### Development Strategy
1. **Start with basics** - Get a simple robot moving first
2. **Test incrementally** - Don't write everything at once
3. **Commit often** - Use Git to save versions
4. **Document as you go** - Don't leave it to the end
5. **Ask for help** - Use office hours and forums

### Common Pitfalls to Avoid
❌ Trying to implement everything at once  
❌ Not testing edge cases  
❌ Waiting until the last day  
❌ Forgetting to document  
❌ Not handling errors  
❌ Making code too complex  

### Success Patterns
✅ Break project into small tasks  
✅ Test each component separately  
✅ Start simple, add features gradually  
✅ Get feedback early  
✅ Use print statements to debug  
✅ Keep code organized and clean  

---

## 🚀 Submission

### Where to Submit
- Upload your files to the Capstone assignment in Canvas
- Due: Friday of Week 15 (see Canvas for the date)

### File Checklist
- [ ] `LastName_FirstName_RoboticsCapstone.ipynb` (your code, explanations, and README)
- [ ] `reflection.pdf` (or .docx)
- [ ] Optional bonus: `demo_video.mp4` (or a link)
- [ ] Any additional files your notebook needs (world maps, data, etc.)

---

## 🎓 Graduate Students Only

### Additional Deliverable: Theoretical Analysis

**1-page supplement addressing:**
- Connection to information science theory
- Relevant literature (3+ citations)
- Ethical considerations specific to LIS context
- Potential real-world applications in libraries

---

## 🌟 Example Projects (For Inspiration)

### Simple but Complete
- Library robot that navigates aisles
- Uses basic right-hand rule
- Logs all movements
- Finds books by coordinates

### Medium Complexity
- Emergency navigator with pathfinding
- Handles dynamic obstacles
- Visualizes paths
- Saves routes to file

### Advanced
- AI robot that learns optimal paths
- Multi-robot coordination
- Real-time web visualization
- Database integration

---

## 📚 Resources

### From the Course
- Week 12: OOP concepts
- Week 13: Robotics simulation basics
- Week 14: [Path Planning: BFS and A*](path-planning.ipynb)
- All previous weeks' concepts

### External Resources
- Python documentation
- Stack Overflow
- Office hours (Mondays 2:30-3:30pm on Zoom)
- Discussion forums

---

## 🎉 After This Course

### You Can Now:
✅ Write complete Python programs from scratch  
✅ Use all major data structures  
✅ Connect to databases and APIs  
✅ Apply OOP principles  
✅ Build autonomous systems  
✅ Debug complex code  
✅ Think computationally  

### Next Steps:
- **Advanced Python** - Decorators, generators, async
- **Data Science** - more Pandas and NumPy, scikit-learn
- **Web Development** - Flask, Django
- **AI/ML** - TensorFlow, PyTorch
- **Contribute to open source**

### Career Paths:
- Data Analyst
- Software Developer
- Information Systems Designer
- Digital Librarian
- Automation Specialist
- Research Programmer

---

## 🙏 Thank You!

Thank you for your hard work and dedication this semester. Programming is a journey, not a destination. Keep coding, keep learning, and keep building!

**You're now a Python programmer who can build robots!** 🤖

---

**Ready to build?** Review [Week 13: Robotics Basics](../week13/overview.md) for help!

**Questions?** Attend office hours or post in the discussion forum!

**Good luck!** 🚀

---

## 🤖 Foundations First: AI and This Week

By now you can read, test, and question code, whoever wrote it. That is the skill that makes AI coding tools useful instead of risky.

## Final Submission Checklist

Before submitting, verify:
- [ ] Code runs without errors
- [ ] All features work as described
- [ ] Documentation is complete
- [ ] Reflection addresses all prompts
- [ ] Files are properly named
- [ ] If you worked with a partner, your contributions are stated
- [ ] (Bonus) Demo video is clear and concise
- [ ] Submitted to Canvas before deadline

**Now go build an amazing robot!** 🎉
