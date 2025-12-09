#!/usr/bin/env python
"""
Run the QA Visualization Web Application
"""

import argparse
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from eval_vis.app import app


def main():
    parser = argparse.ArgumentParser(description='QA Visualization Web Application')
    parser.add_argument('--host', default='0.0.0.0', help='Host to bind to (default: 0.0.0.0)')
    parser.add_argument('--port', type=int, default=5000, help='Port to bind to (default: 5000)')
    parser.add_argument('--debug', action='store_true', help='Enable debug mode')
    
    args = parser.parse_args()
    
    print(f"""
    ╔════════════════════════════════════════════════════════════╗
    ║     QA Dataset Visualization System                        ║
    ║                                                            ║
    ║  Starting server at http://{args.host}:{args.port}
    ║                                                            ║
    ║  Features:                                                 ║
    ║  ✓ Multi-format JSON support                              ║
    ║  ✓ Real-time statistics                                   ║
    ║  ✓ Interactive QA browsing                                ║
    ║  ✓ Image visualization                                    ║
    ║  ✓ Advanced filtering & search                            ║
    ║                                                            ║
    ║  Press Ctrl+C to stop the server                          ║
    ╚════════════════════════════════════════════════════════════╝
    """)
    
    app.run(
        host=args.host,
        port=args.port,
        debug=args.debug,
        use_reloader=args.debug
    )


if __name__ == '__main__':
    main()
