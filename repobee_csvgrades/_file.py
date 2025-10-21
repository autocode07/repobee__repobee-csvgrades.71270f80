"""Utility functions for file I/O.

.. module:: _file
    :synopsis: Utility functions for file I/O.

.. moduleauthor:: Simon Larsén
"""
import csv
import sys
import pathlib

import repobee_plug as plug


def read_results_file(results_file):
    if not results_file.is_file():
        raise plug.PlugError(f"no such file: {str(results_file)}")
    return plug.json_to_result_mapping(
        results_file.read_text(encoding=sys.getdefaultencoding())
    )


def read_grades_file(grades_file: pathlib.Path):
    if not grades_file.is_file():
        raise plug.PlugError(f"no such file: {str(grades_file)}")
    with open(
        grades_file, encoding=sys.getdefaultencoding(), mode="r"
    ) as file:
        grades_file_contents = [
            [cell.strip() for cell in row]
            for row in csv.reader(file, delimiter=",")
        ]
        return grades_file_contents[0], grades_file_contents[1:]


def write_edit_msg(new_grades, master_repo_names, edit_msg_file):
    """TODO: Implement this function"""
    with open(
        str(edit_msg_file), mode="w", encoding=sys.getdefaultencoding()
    ) as file:
        file.write("Grade updates:\n\n")
        for repo_name in master_repo_names:
            if repo_name in new_grades:
                file.write(f"Repository: {repo_name}\n")
                file.write(f"Grade: {new_grades[repo_name]}\n\n")


def write_grades_file(grades_file, grades):
    with open(
        str(grades_file), mode="w", encoding=sys.getdefaultencoding()
    ) as dst:
        writer = csv.writer(dst, delimiter=",")
        writer.writerows(grades.csv)
