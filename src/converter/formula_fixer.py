"""
Formula fixer module - Fix LaTeX formula formatting in Markdown
"""

import re
from typing import Tuple, List


def fix_formulas(content: str) -> Tuple[str, List[str]]:
    """
    Fix formula formats in markdown content

    Transforms:
    - $ \n formula \n $ → $$\nformula\n$$ (block formula)
    - $ formula $ → $formula$ (inline formula, no spaces)

    Args:
        content: Markdown content string

    Returns:
        Tuple of (fixed_content, list_of_changes)
    """
    changes = []

    # Pattern 1: Fix $ \n formula \n $ -> $$\nformula\n$$
    # Match multiline formulas (single $ at start/end with newlines in between)
    pattern1 = r'\$\s*\n((?:(?!\$)[\s\S])*?)\n\s*\$'

    def replace1(match):
        formula = match.group(1).strip()
        changes.append(f"Fixed block formula: {formula[:50]}...")
        return f'$$\n{formula}\n$$'

    content = re.sub(pattern1, replace1, content)

    # Pattern 2: Fix $ formula $ (with spaces) -> $formula$ (inline)
    # But be careful not to affect $$ format
    pattern2 = r'(?<!\$)\$\s+([^\$\n]+?)\s+\$(?!\$)'

    def replace2(match):
        formula = match.group(1).strip()
        # If formula is long, it's probably a display formula, use $$
        if len(formula) > 50 or '\n' in formula:
            changes.append(f"Fixed long formula to block: {formula[:50]}...")
            return f'$$\n{formula}\n$$'
        else:
            changes.append(f"Fixed inline formula: {formula[:30]}...")
            return f'${formula}$'

    content = re.sub(pattern2, replace2, content)

    return content, changes
