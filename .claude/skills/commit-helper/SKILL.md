---
name: commit-helper
description: A skill for crafting well-structured git commit messages following conventional commits and best practices. Use this when creating commits, reviewing commit messages, or helping format changes for version control.
---

# Commit Helper

When invoked, help create clear, well-structured git commit messages following these guidelines.

## Commit Message Format

Use the Conventional Commits specification:

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types
- **feat**: A new feature
- **fix**: A bug fix
- **docs**: Documentation only changes
- **style**: Changes that do not affect the meaning of the code (formatting, semicolons, etc.)
- **refactor**: Code change that neither fixes a bug nor adds a feature
- **perf**: Code change that improves performance
- **test**: Adding missing tests or correcting existing tests
- **build**: Changes that affect the build system or external dependencies
- **ci**: Changes to CI configuration files and scripts
- **chore**: Other changes that don't modify src or test files

### Subject Line Rules
- Use imperative mood ("add" not "added" or "adds")
- Do not capitalize the first letter
- No period at the end
- Maximum 50 characters (hard limit: 72)
- Focus on the "what" and "why", not "how"

### Body (Optional)
- Separate from subject with a blank line
- Wrap at 72 characters
- Explain what changed and why, not how
- Use bullet points for multiple items

### Footer (Optional)
- Reference issues: `Fixes #123`, `Closes #456`
- Note breaking changes: `BREAKING CHANGE: description`

## Workflow

1. Run `git status` to see staged and unstaged changes
2. Run `git diff --staged` to review what will be committed
3. Optionally run `git log --oneline -5` to see recent commit style
4. Analyze the changes and determine the appropriate type and scope
5. Draft a commit message following the format above
6. Create the commit

## Examples

### Simple feature
```
feat(auth): add password reset functionality
```

### Bug fix with body
```
fix(api): handle null response from user service

The user service returns null when the user is not found.
Previously this caused a crash. Now we return a 404 response.

Fixes #892
```

### Breaking change
```
feat(api)!: change authentication endpoint response format

BREAKING CHANGE: The /auth/login endpoint now returns
{ token, user } instead of just the token string.
```

## Co-authorship

Always append the co-author line at the end of commits:

```
Co-Authored-By: Claude Opus 4.5 <noreply@anthropic.com>
```
