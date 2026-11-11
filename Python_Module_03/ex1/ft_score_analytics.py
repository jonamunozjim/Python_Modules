#!/usr/bin/env python3
import sys

if __name__ == "__main__":
    ac = len(sys.argv)
    total_players = 0
    scores = []
    print("=== Player Score Analytics ===")
    i = 1
    while i < ac:
        try:
            scores.append(int(sys.argv[i]))
            total_players += 1
        except ValueError:
            print(f"Invalid parameter: '{sys.argv[i]}'")
        i += 1
    if total_players > 0:
        print(f"Scores processed: {scores}")
        print(f"Total players: {total_players}")
        print(f"Total score: {sum(scores)}")
        print(f"Average score: {sum(scores)/total_players:.1f}")
        print(f"High score: {max(scores)}")
        print(f"Low score: {min(scores)}")
        print(f"Score range: {max(scores) - min(scores)}")

    else:
        print("No scores provided.", end=" ")
        print("Usage: python3 ft_score_analytics.py <score1> <score2> ...")
