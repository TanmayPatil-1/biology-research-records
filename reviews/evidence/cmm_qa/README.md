# A second computation using the archived article alone

[The main review](../cmm/README.md) reconstructs several tables from published inputs. This [standalone check](check_xml.py) uses Python decimal arithmetic and the public XML article. The script begins with the source URL and commands. It checks the archive's exact SHA-256 before parsing. The grid and candidate enrollment parameters came from the original reconstruction. This is a separate implementation on the same data, with no claim of external validation or knowledge of the original workbook.

[Recorded results](checked.txt) include the negative control that changes one rounded result while preserving the 188 other cells.
