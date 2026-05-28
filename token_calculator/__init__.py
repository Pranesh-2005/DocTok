"""
Token Calculator - Production-grade token counter for documents.

Examples:
    Single file:
        >>> from token_calculator import count_file
        >>> result = count_file("document.pdf")
        >>> print(f"Tokens: {result.gpt_tokens}")

    Batch processing:
        >>> from token_calculator import count_files_batch
        >>> results = count_files_batch(["doc1.pdf", "doc2.docx"])
        >>> print(f"Total: {results.total_tokens}")

    CLI:
        $ token_calculator document.pdf
        $ token_calculator ./documents/ --workers 8 --output results.json
"""

from .core import (
    count_file,
    count_files_batch,
    FileResult,
    BatchResult,
    TokenCounterError,
    UnsupportedFileError,
    FileTooLargeError,
    InvalidFileFormatError,
    FileTimeoutError,
    MemoryLimitError,
    ExtractionError,
    SUPPORTED_EXTENSIONS,
    setup_logging,
)

__version__ = "1.0.0"
__author__ = "Pranesh"
__email__ = "praneshmadhan646@gmail.com"
__license__ = "MIT"
__description__ = "Production-grade token counter for PDF, TXT, DOCX, MD, and PPTX files using real GPT tokenization via tiktoken"

__all__ = [
    "count_file",
    "count_files_batch",
    "FileResult",
    "BatchResult",
    "TokenCounterError",
    "UnsupportedFileError",
    "FileTooLargeError",
    "InvalidFileFormatError",
    "FileTimeoutError",
    "MemoryLimitError",
    "ExtractionError",
    "SUPPORTED_EXTENSIONS",
    "setup_logging",
    "__version__",
]