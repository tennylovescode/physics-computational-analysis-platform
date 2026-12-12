"""Command-line interface for the physics analysis tools."""
import argparse
from .simulations import projectile_motion, harmonic_oscillator
from .analysis import analyse_motion_csv, motion_summary
from .plots import plot_projectile, plot_oscillator, plot_motion


def main():
    parser = argparse.ArgumentParser(description="Physics Computational Analysis Platform")
    commands = parser.add_subparsers(dest="command", required=True)
    projectile = commands.add_parser("projectile", help="Simulate ideal projectile motion")
    projectile.add_argument("--speed", type=float, default=20.0)
    projectile.add_argument("--angle", type=float, default=45.0)
    projectile.add_argument("--height", type=float, default=0.0)
    projectile.add_argument("--output", default="projectile.png")
    oscillator = commands.add_parser("oscillator", help="Simulate a mass-spring oscillator")
    oscillator.add_argument("--mass", type=float, default=1.0)
    oscillator.add_argument("--spring", type=float, default=4.0)
    oscillator.add_argument("--amplitude", type=float, default=1.0)
    oscillator.add_argument("--duration", type=float, default=10.0)
    oscillator.add_argument("--output", default="oscillator.png")
    analyse = commands.add_parser("analyse", help="Analyse measured motion in a CSV")
    analyse.add_argument("csv")
    analyse.add_argument("--output", default="motion_analysis.png")
    analyse.add_argument("--csv-output", default="motion_results.csv")
    args = parser.parse_args()
    if args.command == "projectile":
        t, x, y = projectile_motion(args.speed, args.angle, args.height)
        plot_projectile(t, x, y, args.output)
        print(f"Flight time: {t[-1]:.3f} s | Range: {x[-1]:.3f} m | Plot: {args.output}")
    elif args.command == "oscillator":
        result = harmonic_oscillator(args.mass, args.spring, args.amplitude,
                                     duration=args.duration)
        plot_oscillator(result, args.output)
        print(f"Angular frequency: {result['angular_frequency']:.3f} rad/s | Plot: {args.output}")
    else:
        frame = analyse_motion_csv(args.csv)
        frame.to_csv(args.csv_output, index=False)
        plot_motion(frame, args.output)
        for key, value in motion_summary(frame).items():
            print(f"{key.replace('_', ' ').title()}: {value:.4f}")
        print(f"Results: {args.csv_output} | Plot: {args.output}")

if __name__ == "__main__":
    main()
