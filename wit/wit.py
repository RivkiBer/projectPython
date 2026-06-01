# -*- coding: utf-8 -*-

import add as add_module
import commit as commit_module
import init as init_module
from status import show_status
import checkout as checkout_module
import push as push_module


def commits():
    """commit"""
    commit_module.create_commit(r"C:\Users\PC\Desktop\projectPython\wit")


def status():
    """הצגת סטטוס של הקבצים"""
    show_status()


def checkout():
    """checkout לקומיט מסוים"""
    checkout_module.move_checkout('a588ac1e', r"C:\Users\PC\Desktop\projectPython\wit")


def init():
    """אתחול wit"""
    init_module.create_init(r"C:\Users\PC\Desktop\projectPython\wit")


def add():
    """הוספת קבצים ל-stage"""
    add_module.add_to_stage(r"C:\Users\PC\Desktop\projectPython\wit")


def push():
    """push עם ניתוח קוד"""
    push_module.push()


if __name__ == "__main__":
    status()