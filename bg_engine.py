"""
HM Background Remover — Python Engine
=======================================
This is where your background removal logic lives.
app.py calls remove_background() and stays out of the way.
"""

from withoutbg import WithoutBG


def remove_background(input_path: str, output_path: str) -> tuple[bool, str]:
    """
    Remove the background from an image.

    Args:
        input_path:  Path to the uploaded image file.
        output_path: Path where the result (PNG with transparency) will be saved.

    Returns:
        (True, "")           on success
        (False, error_msg)   on failure
    """
    try:
        img    = WithoutBG.opensource()
        result = img.remove_background(input_path)
        result.save(output_path)
        return True, ""

    except FileNotFoundError:
        return False, f"Input file not found: {input_path}"

    except Exception as e:
        return False, f"Background removal failed: {str(e)}"