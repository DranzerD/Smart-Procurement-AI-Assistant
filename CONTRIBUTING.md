# Contributing to Smart Procurement AI Assistant

Thank you for your interest in contributing to Smart Procurement AI Assistant! This document provides guidelines and instructions for contributing.

## Code of Conduct

By participating in this project, you agree to maintain a respectful and inclusive environment.

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in Issues
2. If not, create a new issue with:
   - Clear, descriptive title
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details (OS, Python version)
   - Code samples or error messages

### Suggesting Enhancements

1. Check if the enhancement has been suggested
2. Create an issue describing:
   - The problem it solves
   - Proposed solution
   - Alternative solutions considered
   - Impact on existing functionality

### Pull Requests

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Make your changes following our coding standards
4. Write or update tests as needed
5. Ensure all tests pass: `pytest`
6. Update documentation
7. Commit with clear messages: `git commit -m "Add feature X"`
8. Push to your fork: `git push origin feature/your-feature-name`
9. Submit a pull request

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/smart-procurement-ai-assistant.git
cd smart-procurement-ai-assistant

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Install pre-commit hooks (optional)
pre-commit install
```

## Coding Standards

### Python Style Guide

- Follow PEP 8
- Use Black for formatting: `black src/ tests/`
- Use type hints for all function parameters and returns
- Maximum line length: 100 characters

### Documentation

- Write docstrings for all public modules, classes, and functions
- Use Google-style docstrings
- Update README.md for user-facing changes
- Add inline comments for complex logic

### Testing

- Write unit tests for new features
- Maintain >80% code coverage
- Run tests before committing: `pytest tests/ -v --cov=src`
- Test on multiple Python versions if possible

### Commit Messages

- Use present tense: "Add feature" not "Added feature"
- Use imperative mood: "Move cursor to..." not "Moves cursor to..."
- Limit first line to 72 characters
- Reference issues: "Fix #123: Description"

## Project Structure

```
src/
  data/         - Data loading and processing
  models/       - Machine learning models
  visualization/ - Plotting and charts
  reporting/    - Report generation
  utils/        - Utility functions
tests/          - Unit tests mirroring src/ structure
```

## Testing Guidelines

- Place tests in `tests/` directory
- Mirror the `src/` structure
- Name test files `test_*.py`
- Use pytest fixtures for common setup
- Mock external dependencies
- Test edge cases and error conditions

## Review Process

1. Automated checks must pass (CI/CD)
2. Code review by maintainer(s)
3. Discussion and revisions as needed
4. Approval and merge

## Release Process

1. Update version in `src/__init__.py` and `setup.py`
2. Update CHANGELOG.md
3. Create release tag: `git tag -a v1.0.0 -m "Release v1.0.0"`
4. Push tag: `git push origin v1.0.0`
5. Create GitHub release with notes

## Questions?

Feel free to open an issue for questions or reach out to the maintainers.

Thank you for contributing! 🎉
