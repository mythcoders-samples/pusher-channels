#!/usr/bin/env python3
"""
MythCoders Introduction
A creative way to introduce MythCoders and connect with our community
"""

import sys
import webbrowser
from datetime import datetime


def print_colored(text, color_code):
    """Print colored text using ANSI color codes"""
    colors = {
        'red': '\033[91m',
        'green': '\033[92m',
        'yellow': '\033[93m',
        'blue': '\033[94m',
        'magenta': '\033[95m',
        'cyan': '\033[96m',
        'white': '\033[97m',
        'bold': '\033[1m',
        'reset': '\033[0m'
    }
    return f"{colors.get(color_code, '')}{text}{colors.get('reset', '')}"


def print_banner():
    """Print the MythCoders banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║     ███╗   ███╗██╗   ██╗████████╗██╗  ██╗                   ║
    ║     ████╗ ████║╚██╗ ██╔╝╚══██╔══╝██║  ██║                   ║
    ║     ██╔████╔██║ ╚████╔╝    ██║   ███████║                   ║
    ║     ██║╚██╔╝██║  ╚██╔╝     ██║   ██╔══██║                   ║
    ║     ██║ ╚═╝ ██║   ██║      ██║   ██║  ██║                   ║
    ║     ╚═╝     ╚═╝   ╚═╝      ╚═╝   ╚═╝  ╚═╝                   ║
    ║                                                              ║
    ║          🚀 Where Code Meets Creativity 🚀                   ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(print_colored(banner, 'cyan'))


def print_welcome():
    """Print welcome message"""
    welcome = """
    ┌─────────────────────────────────────────────────────────────┐
    │                                                             │
    │  Welcome to MythCoders! 🎉                                  │
    │                                                             │
    │  We're passionate about coding, teaching, and building      │
    │  amazing projects. Join our community and level up your     │
    │  programming skills!                                         │
    │                                                             │
    └─────────────────────────────────────────────────────────────┘
    """
    print(print_colored(welcome, 'green'))


def print_links():
    """Print social media and contact links"""
    links = {
        'YouTube': {
            'url': 'https://www.youtube.com/@Mythcoders',
            'icon': '📺',
            'description': 'Subscribe for coding tutorials, project walkthroughs, and tech tips!'
        },
        'GitHub': {
            'url': 'https://github.com/mythcoders-samples',
            'icon': '💻',
            'description': 'Check out our open-source projects and contribute!'
        },
        'Medium': {
            'url': 'https://medium.com/@connect.mythcoders',
            'icon': '✍️',
            'description': 'Read our latest articles and coding insights!'
        },
        'Email': {
            'url': 'connect.mythcoders@gmail.com',
            'icon': '📧',
            'description': 'Reach out to us for collaborations, questions, or feedback!'
        }
    }
    
    print(print_colored("\n" + "="*65, 'yellow'))
    print(print_colored("  🔗 Connect With Us", 'bold'))
    print(print_colored("="*65, 'yellow') + "\n")
    
    for platform, info in links.items():
        print(print_colored(f"  {info['icon']}  {platform}:", 'cyan'))
        print(print_colored(f"     {info['url']}", 'white'))
        print(print_colored(f"     {info['description']}", 'white'))
        print()


def print_subscribe_prompt():
    """Print subscription prompt"""
    subscribe = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║  🎯 Don't Miss Out! Subscribe to Our YouTube Channel! 🎯    ║
    ║                                                              ║
    ║  • Weekly coding tutorials                                  ║
    ║  • Real-world project builds                                ║
    ║  • Tech tips and tricks                                     ║
    ║  • Community Q&A sessions                                   ║
    ║                                                              ║
    ║  Hit that SUBSCRIBE button and ring the bell! 🔔            ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(print_colored(subscribe, 'yellow'))


def open_link_interactive(url, platform):
    """Ask user if they want to open a link"""
    response = input(print_colored(f"\n  Open {platform} in browser? (y/n): ", 'cyan')).strip().lower()
    if response in ['y', 'yes']:
        try:
            webbrowser.open(url)
            print(print_colored(f"  ✓ Opening {platform}...", 'green'))
        except Exception as e:
            print(print_colored(f"  ✗ Could not open browser: {e}", 'red'))
            print(print_colored(f"  Please visit: {url}", 'white'))


def print_footer():
    """Print footer message"""
    footer = """
    ┌─────────────────────────────────────────────────────────────┐
    │                                                             │
    │  💡 Tip: Follow us on all platforms to stay updated!        │
    │                                                             │
    │  Have questions or want to collaborate?                     │
    │  Drop us an email - we'd love to hear from you! 📬          │
    │                                                             │
    │  Happy Coding! 🚀                                           │
    │                                                             │
    └─────────────────────────────────────────────────────────────┘
    """
    print(print_colored(footer, 'magenta'))


def main():
    """Main function to display MythCoders introduction"""
    # Clear screen (optional, works on Unix-like systems)
    import os
    os.system('clear' if os.name != 'nt' else 'cls')
    
    # Print banner
    print_banner()
    
    # Print welcome message
    print_welcome()
    
    # Print links
    print_links()
    
    # Print subscription prompt
    print_subscribe_prompt()
    
    # Interactive link opening
    print(print_colored("\n" + "="*65, 'yellow'))
    print(print_colored("  🚀 Quick Actions", 'bold'))
    print(print_colored("="*65, 'yellow'))
    
    links = {
        'YouTube': 'https://www.youtube.com/@Mythcoders',
        'GitHub': 'https://github.com/mythcoders-samples',
        'Medium': 'https://medium.com/@connect.mythcoders',
        'Email': 'mailto:connect.mythcoders@gmail.com'
    }
    
    for platform, url in links.items():
        open_link_interactive(url, platform)
    
    # Print footer
    print_footer()
    
    # Final message
    print(print_colored(f"\n  Generated on {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", 'white'))
    print(print_colored("  Thank you for checking out MythCoders! 🙏\n", 'green'))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(print_colored("\n\n  👋 Thanks for visiting MythCoders! See you soon!\n", 'yellow'))
        sys.exit(0)
    except Exception as e:
        print(print_colored(f"\n  ✗ An error occurred: {e}", 'red'))
        sys.exit(1)
