from dataclasses import dataclass
from typing import Callable
import unittest

from clockchecker import *


@dataclass
class PuzzleDef:
    # The puzzle(s) to be solved
    puzzle: Puzzle | tuple[Puzzle, ...]
    # All allowed solutions, in the form of tuples of starting characters
    solutions: tuple[tuple[type[Character], ...]] = ()
    # Some solutions are also determined by the end-state characters
    solution_endchars: tuple[tuple[type[Character], ...]] = None
    # An extra validation function, runs on each solution
    solution_condition: Callable[[State], bool] | None = None
    # Defines a custom solve method that generates solutions
    solve_override: StateGen | None = None


def puzzle_NQT1():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1erb5e2/can_the_sober_savant_solve_the_puzzle

    You, Tim, Sula, Oscar, Matt, Anna = range(6)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Savant, day_info={
                1: Savant.Ping(
                    IsInPlay(Investigator),
                    IsEvil(Tim) | IsEvil(Anna)
                ),
                2: Savant.Ping(
                    Chef.Ping(1),
                    DrunkBetweenTownsfolk()
                ),
                3: Savant.Ping(
                    IsCategory(Tim, Minion) | IsCategory(Sula, Minion),
                    ~IsInPlay(Noble)
                ),
            }),
            Player('Tim', claim=Knight, night_info={
                1: Knight.Ping(Sula, Anna)
            }),
            Player('Sula', claim=Steward, night_info={
                1: Steward.Ping(Matt)
            }),
            Player('Oscar', claim=Investigator, night_info={
                1: Investigator.Ping(Sula, Anna, Goblin)
            }),
            Player('Matt', claim=Noble, night_info={
                1: Noble.Ping(Tim, Sula, Oscar)
            }),
            Player('Anna', claim=Seamstress, night_info={
                1: Seamstress.Ping(Sula, Oscar, same=False)
            }),
        ],
        hidden_characters=[Leviathan, Goblin, Drunk],
        hidden_self=[],
    )
    solutions = (
        (Savant, Goblin, Steward, Drunk, Noble, Leviathan),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT2():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1ewxu0r/weekly_puzzle_2_come_fly_with_me/

    You, Steph, Fraser, Tim, Sarah, Matthew, Anna, Sula = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Seamstress, night_info={
                1: Seamstress.Ping(Matthew, Sula, same=True)
            }),
            Player('Steph', claim=Knight, night_info={
                1: Knight.Ping(Tim, Sula)
            }),
            Player('Fraser', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Sarah, Anna, demon=False),
                2: FortuneTeller.Ping(You, Fraser, demon=False),
                3: FortuneTeller.Ping(Steph, Sarah, demon=False),
            }),
            Player('Tim', claim=Saint),
            Player('Sarah', claim=Investigator, night_info={
                1: Investigator.Ping(Matthew, Fraser, Goblin)
            }),
            Player('Matthew', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        Steph: Knight,
                        Sarah: Leviathan,
                        Anna: Goblin,
                        Sula: Goblin,
                        You: Seamstress,
                    })
                },
                night_info={2: Juggler.Ping(2)}
            ),
            Player('Anna', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(1)
            }),
            Player('Sula', claim=Balloonist, night_info={
                1: Balloonist.Ping(Tim),
                2: Balloonist.Ping(Matthew),
                3: Balloonist.Ping(Steph),
            }),
        ],
        hidden_characters=[Leviathan, Goblin, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Drunk, Knight, FortuneTeller, Saint, Goblin, Leviathan, Clockmaker,
            Balloonist),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT3a():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1f2jht3/weekly_puzzle_3a_3b_not_throwing_away_my_shot/

    You, Aoife, Tom, Sula, Matthew, Oscar, Josh = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Slayer, day_info={
                1: Slayer.Shot(Tom, died=True),
            }),
            Player('Aoife', claim=Chef, night_info={
                1: Chef.Ping(0)
            }),
            Player('Tom', claim=Recluse),
            Player('Sula', claim=Investigator, night_info={
                1: Investigator.Ping(You, Aoife, Baron)
            }),
            Player('Matthew', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Aoife, Oscar, Librarian)
            }),
            Player('Oscar', claim=Librarian, night_info={
                1: Librarian.Ping(None)
            }),
            Player('Josh', claim=Empath, night_info={
                1: Empath.Ping(0)
            }),
        ],
        hidden_characters=[Imp, Baron, Spy, Poisoner, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Slayer, Baron, Recluse, Investigator, Imp, Drunk, Empath),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT3b():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1f2jht3/weekly_puzzle_3a_3b_not_throwing_away_my_shot/

    You, Tim, Sarah, Hannah, Dan, Anna, Matt, Fraser = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Slayer, day_info={
                1: Slayer.Shot(Anna, died=True)
            }),
            Player('Tim', claim=Librarian, night_info={
                1: Librarian.Ping(You, Hannah, Drunk)
            }),
            Player('Sarah', claim=Investigator, night_info={
                1: Investigator.Ping(Tim, Fraser, ScarletWoman)
            }),
            Player('Hannah', claim=Saint),
            Player('Dan', claim=Chef, night_info={
                1: Chef.Ping(0)
            }),
            Player('Anna', claim=Recluse),
            Player('Matt', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Tim, Dan, Librarian)
            }),
            Player('Fraser', claim=Empath, night_info={
                1: Empath.Ping(0)
            }),
        ],
        hidden_characters=[Imp, Baron, Spy, Poisoner, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Slayer, Librarian, Imp, Spy, Chef, Recluse, Washerwoman, Empath),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT4():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1f823s4/weekly_puzzle_4_the_manyheaded_monster/

    You, Anna, Dan, Fraser, Sarah, Tim, Matt, Hannah = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Investigator, night_info={
                1: Investigator.Ping(Matt, Hannah, Marionette)
            }),
            Player('Anna', claim=Empath, night_info={
                1: Empath.Ping(2)
            }),
            Player('Dan', claim=Undertaker, night_info={
                2: Undertaker.Ping(Anna, Empath)
            }),
            Player('Fraser', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Anna, Tim, demon=True),
                2: FortuneTeller.Ping(You, Fraser, demon=False),
                3: FortuneTeller.Ping(You, Sarah, demon=True),
            }),
            Player('Sarah', claim=Librarian, night_info={
                1: Librarian.Ping(You, Hannah, Drunk)
            }),
            Player('Tim', claim=Recluse),
            Player('Matt', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: Investigator,
                        Dan: LordOfTyphon,
                        Tim: Recluse,
                        Hannah: Dreamer,
                    }
                )},
                night_info={2: Juggler.Ping(1)}
            ),
            Player('Hannah', claim=Dreamer, night_info={
                1: Dreamer.Ping(You, Investigator, LordOfTyphon)
            }),
        ],
        day_events={
            1: Execution(Anna, died=True),
            2: Execution(Dan, died=True),
        },
        night_deaths={2: Hannah, 3: Tim},
        hidden_characters=[LordOfTyphon, Marionette, Poisoner, Drunk],
        hidden_self=[Drunk, Marionette],
    )
    solutions = (
        (Investigator, Drunk, Marionette, LordOfTyphon, Poisoner, Recluse,
            Juggler, Dreamer),
        (Investigator, Drunk, Poisoner, LordOfTyphon, Marionette, Recluse,
            Juggler, Dreamer),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT5a():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1fcriex/weekly_puzzle_5a_5b_you_only_guess_twice/

    You, Dan, Tom, Matt, Anna, Hannah, Oscar = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Alsaahir),
            Player('Dan', claim=Noble, night_info={
                1: Noble.Ping(Tom, Anna, Hannah)
            }),
            Player('Tom', claim=Knight, night_info={
                1: Knight.Ping(Dan, Anna)
            }),
            Player('Matt', claim=Investigator, night_info={
                1: Investigator.Ping(Anna, Oscar, Goblin)
            }),
            Player('Anna', claim=Empath, night_info={
                1: Empath.Ping(Dan)
            }),
            Player('Hannah', claim=Steward, night_info={
                1: Steward.Ping(Tom)
            }),
            Player('Oscar', claim=Seamstress, night_info={
                1: Seamstress.Ping(Tom, Hannah, same=False)
            }),
        ],
        hidden_characters=[Leviathan, Goblin],
        hidden_self=[],
    )
    solutions = (
        (Alsaahir, Noble, Knight, Investigator, Empath, Leviathan, Goblin),
        (Alsaahir, Noble, Knight, Investigator, Goblin, Steward, Leviathan),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT5b():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1fcriex/weekly_puzzle_5a_5b_you_only_guess_twice/

    You, Sarah, Tim, Matthew, Steph, Aoife, Fraser = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Juggler),
            Player('Sarah', claim=Empath, night_info={
                1: Empath.Ping(You)
            }),
            Player('Tim', claim=Seamstress, night_info={
                1: Seamstress.Ping(You, Fraser, same=True)
            }),
            Player('Matthew', claim=Steward, night_info={
                1: Steward.Ping(You)
            }),
            Player('Steph', claim=Investigator, night_info={
                1: Investigator.Ping(Sarah, Fraser, Goblin)
            }),
            Player('Aoife', claim=Noble, night_info={
                1: Noble.Ping(Sarah, Tim, Matthew)
            }),
            Player('Fraser', claim=Knight, night_info={
                1: Knight.Ping(You, Steph)
            }),
        ],
        hidden_characters=[Leviathan, Goblin],
        hidden_self=[],
    )
    solutions = (
        (Juggler, Leviathan, Seamstress, Steward, Goblin, Noble, Knight),
        (Juggler, Empath, Seamstress, Leviathan, Goblin, Noble, Knight),
        (Juggler, Goblin, Seamstress, Steward, Investigator, Leviathan, Knight),
        (Juggler, Empath, Seamstress, Steward, Goblin, Leviathan, Knight),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT6():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1fj1h0c/weekly_puzzle_6_super_marionette_bros/

    You, Sarah, Tim, Dan, Aoife, Sula, Steph, Fraser, Matthew = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Librarian, night_info={
                1: Librarian.Ping(Sula, Fraser, Drunk)
            }),
            Player('Sarah', claim=Saint),
            Player('Tim', claim=Noble, night_info={
                1: Noble.Ping(Aoife, Sula, Fraser)
            }),
            Player('Dan', claim=Seamstress, night_info={
                1: Seamstress.Ping(Aoife, Tim, same=False)
            }),
            Player('Aoife', claim=Investigator, night_info={
                1: Investigator.Ping(Dan, Matthew, Marionette)
            }),
            Player('Sula', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: Librarian,
                        Tim: Marionette,
                        Dan: Vortox,
                        Fraser: Drunk,
                        Matthew: Pukka,
                    })
                },
                night_info={2: Juggler.Ping(2)}
            ),
            Player('Steph', claim=Knight, night_info={
                1: Knight.Ping(Sarah, Dan)
            }),
            Player('Fraser', claim=Empath, night_info={
                1: Empath.Ping(0)
            }),
            Player('Matthew', claim=Steward, night_info={
                1: Steward.Ping(Dan)
            }),
        ],
        day_events={1: Execution(Fraser, died=True)},
        night_deaths={2: Steph},
        hidden_characters=[NoDashii, Vortox, Pukka, Marionette, Drunk],
        hidden_self=[Drunk, Marionette],
    )
    solutions = (
        (Marionette, Saint, Noble, Seamstress, Investigator, Juggler, Drunk,
            Empath, Vortox),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT7():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1foeq4d/weekly_puzzle_7_the_savant_strikes_back/

    You, Fraser, Sarah, Oscar, Anna, Aoife, Steph, Tim = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Savant, day_info={
                1: Savant.Ping(
                    ExactlyN(N=1, args=[IsEvil(Fraser), IsEvil(Anna), IsEvil(Steph)]),
                    Clockmaker.Ping(3),
                ),
                2: Savant.Ping(
                    CharAttrEq(Sarah, 'red_herring', Sarah),
                    (
                        IsCharacter(Fraser, VillageIdiot)
                        & CharAttrEq(Fraser, 'self_droison', True)
                    ),
                ),
                3: Savant.Ping(
                    ExactlyN(N=2, args=[
                        IsInPlay(Juggler),
                        IsInPlay(Shugenja),
                        IsInPlay(VillageIdiot)
                    ]),
                    ExactlyN(N=2, args=[
                        IsCategory(Oscar, Townsfolk),
                        IsCategory(Anna, Townsfolk),
                        IsCategory(Tim, Townsfolk)
                    ]),
                ),
            }),
            Player('Fraser', claim=VillageIdiot, night_info={
                1: VillageIdiot.Ping(Sarah, is_evil=False),
                2: VillageIdiot.Ping(Aoife, is_evil=False),
                3: VillageIdiot.Ping(You, is_evil=False),
            }),
            Player('Sarah', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Oscar, Aoife, demon=False),
                2: FortuneTeller.Ping(You, Sarah, demon=True),
                3: FortuneTeller.Ping(Fraser, Tim, demon=False),
            }),
            Player('Oscar', claim=Investigator, night_info={
                1: Investigator.Ping(Fraser, Steph, Goblin),
            }),
            Player('Anna', claim=Juggler,
                day_info={1: Juggler.Juggle({You: Savant, Tim: VillageIdiot})},
                night_info={2: Juggler.Ping(1)}
            ),
            Player('Aoife', claim=Shugenja, night_info={
                1: Shugenja.Ping(clockwise=False)
            }),
            Player('Steph', claim=Dreamer, night_info={
                1: Dreamer.Ping(Sarah, FortuneTeller, Leviathan),
                2: Dreamer.Ping(You, Savant, Goblin),
                3: Dreamer.Ping(Fraser, Mutant, Goblin),
            }),
            Player('Tim', claim=VillageIdiot, night_info={
                1: VillageIdiot.Ping(Anna, is_evil=False),
                2: VillageIdiot.Ping(Sarah, is_evil=False),
                3: VillageIdiot.Ping(You, is_evil=False),
            }),
        ],
        hidden_characters=[Leviathan, Goblin, Mutant],
        hidden_self=[],
        allow_duplicate_tokens_in_bag=True,
    )
    solutions = (
        (Savant, VillageIdiot, FortuneTeller, Goblin, Leviathan, Shugenja,
            Mutant, VillageIdiot),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT8():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1ftqc28/weekly_puzzle_8_the_stitchup/

    You, Josh, Steph, Anna, Tim, Matthew, Fraser = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Seamstress, night_info={
                1: Seamstress.Ping(Anna, Matthew, same=False)
            }),
            Player('Josh', claim=Seamstress, night_info={
                1: Seamstress.Ping(Anna, Tim, same=False)
            }),
            Player('Steph', claim=Seamstress, night_info={
                1: Seamstress.Ping(Tim, Matthew, same=False)
            }),
            Player('Anna', claim=Seamstress, night_info={
                1: Seamstress.Ping(Josh, Matthew, same=False)
            }),
            Player('Tim', claim=Seamstress, night_info={
                1: Seamstress.Ping(You, Josh, same=False)
            }),
            Player('Matthew', claim=Seamstress, night_info={
                1: Seamstress.Ping(Steph, Fraser, same=False)
            }),
            Player('Fraser', claim=Seamstress, night_info={
                1: Seamstress.Ping(Steph, Anna, same=False)
            }),
        ],
        hidden_characters=[Imp, Poisoner],
        hidden_self=[],
        allow_duplicate_tokens_in_bag=True,
    )
    solutions = (
        (Seamstress, Imp, Poisoner) + (Seamstress,) * 4,
        (Seamstress, Poisoner, Imp) + (Seamstress,) * 4,
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT9():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1fz4jqe/weekly_puzzle_9_the_new_acrobat/

    You, Fraser, Oscar, Josh, Anna, Sula, Hannah = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Acrobat, night_info={
                2: Acrobat.Choice(Fraser),
                3: Acrobat.Choice(Josh),
            }),
            Player('Fraser', claim=Balloonist, night_info={
                1: Balloonist.Ping(Oscar),
                2: Balloonist.Ping(Anna),
                3: Balloonist.Ping(You),
            }),
            Player('Oscar', claim=Gossip, day_info={
                1: Gossip.Gossip(IsCategory(Fraser, Demon)),
                2: Gossip.Gossip(IsCategory(Anna, Demon)),
            }),
            Player('Josh', claim=Knight, night_info={
                1: Knight.Ping(Fraser, Oscar)
            }),
            Player('Anna', claim=Gambler, night_info={
                2: Gambler.Gamble(Sula, Goblin),
                3: Gambler.Gamble(You, Drunk),
            }),
            Player('Sula', claim=Juggler, day_info={
                1: Juggler.Juggle({
                    You: Goblin,
                    Oscar: Gossip,
                    Josh: Knight,
                    Anna: Imp,
                })
            }),
            Player('Hannah', claim=Steward, night_info={
                1: Steward.Ping(Oscar)
            }),
        ],
        night_deaths={
            2: Sula,
            3: [You, Josh, Anna]
        },
        hidden_characters=[Imp, Po, Goblin, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Acrobat, Balloonist, Gossip, Drunk, Imp, Juggler, Goblin),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT10():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1g49r8j/weekly_puzzle_10_dont_overcook_it

    You, Matthew, Dan, Tom, Sula, Fraser, Josh = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Slayer, day_info={
                2: Slayer.Shot(Fraser, died=False)
            }),
            Player('Matthew', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Josh, Imp)
            }),
            Player('Dan', claim=Undertaker, night_info={
                2: Undertaker.Ping(Josh, Poisoner)
            }),
            Player('Tom', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Tom, Sula, demon=False),
                2: FortuneTeller.Ping(Tom, Josh, demon=True),
            }),
            Player('Sula', claim=Chef, night_info={
                1: Chef.Ping(0)
            }),
            Player('Fraser', claim=Recluse),
            Player('Josh', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Dan, Sula, Undertaker)
            }),
        ],
        day_events={1: Execution(Josh)},
        night_deaths={2: Matthew},
        hidden_characters=[Imp, Poisoner, Spy, Baron, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Slayer, Ravenkeeper, Imp, FortuneTeller, Chef, Poisoner, Washerwoman),
    )
    return PuzzleDef(puzzle, solutions)


def _puzzle_NQT11():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1g9k8ny/weekly_puzzle_11_false_is_the_new_black/
    You, Sula, Sarah, Tom, Matthew, Anna, Aoife, Hannah = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(2)
            }),
            Player('Sula', claim=Philosopher, night_info={
                2: [
                    Philosopher.Choice(SnakeCharmer),
                    SnakeCharmer.Choice(Sarah),
                ],
            }),
            Player('Sarah', claim=Dreamer, night_info={
                1: Dreamer.Ping(Matthew, Cerenovus, Seamstress),
                2: Dreamer.Ping(Aoife, Vortox, Mutant),
                3: Dreamer.Ping(You, Vortox, Mutant),
            }),
            Player('Tom', claim=Butler),  # Substitution, no effect on solve
            Player('Matthew', claim=Seamstress,
                night_info={
                    1: Seamstress.Ping(Aoife, Tom, same=True),
                    2: CharacterChange(Artist),
                },
                day_info={2: Artist.Ping(IsCharacter(You, Clockmaker))},
            ),
            Player('Anna', claim=Sage, night_info={
                2: Sage.Ping(Matthew, Hannah),
            }),
            Player('Aoife', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Tom),
                2: SnakeCharmer.Choice(Hannah),
                3: SnakeCharmer.Choice(Matthew),
            }),
            Player('Hannah', claim=Artist, day_info={
                1: Artist.Ping(IsEvil(You)),  # Just something that can't be true
            }),
        ],
        day_events={1: Execution(You), 2: Execution(Sula)},
        night_deaths={2: Anna, 3: Tom},
        hidden_characters=[Vortox, Cerenovus, PitHag, Mutant],
        hidden_self=[],
    )
    solutions = (
        # TODO
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT12a():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1gexyoq/weekly_puzzle_12a_12b_thunderstruck

    You, Tim, Fraser, Hannah, Sarah, Jasmine = range(6)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Dreamer, night_info={
                1: Dreamer.Ping(Sarah, Lunatic, ScarletWoman)
            }),
            Player('Tim', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(2)
            }),
            Player('Fraser', claim=Empath, night_info={
                1: Empath.Ping(0)
            }),
            Player('Hannah', claim=Slayer),
            Player('Sarah', claim=Courtier, night_info={
                1: Courtier.Choice(Vortox)
            }),
            Player('Jasmine', claim=Mayor),
        ],
        day_events={
            1: [
                Doomsayer.Call(player=Hannah, died=Tim),
                Slayer.Shot(player=Hannah, target=Fraser, died=False),
                Doomsayer.Call(player=You, died=Sarah),
            ]
        },
        hidden_characters=[Vortox, Spy, ScarletWoman, Lunatic],
        hidden_self=[],
    )
    solutions = (
        (Dreamer, Clockmaker, Lunatic, Slayer, Spy, Vortox),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT12b():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1gexyoq/weekly_puzzle_12a_12b_thunderstruck

    You, Oscar, Anna, Josh, Fraser, Tom, Aoife, Steph = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Librarian, night_info={
                1: Librarian.Ping(Fraser, Steph, Lunatic)
            }),
            Player('Oscar', claim=Investigator, night_info={
                1: Investigator.Ping(Josh, Fraser, Spy)
            }),
            Player('Anna', claim=Empath, night_info={
                1: Empath.Ping(1)
            }),
            Player('Josh', claim=Mayor),
            Player('Fraser', claim=Slayer),
            Player('Tom', claim=Dreamer, night_info={
                1: Dreamer.Ping(Steph, Lunatic, Spy)
            }),
            Player('Aoife', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(3)
            }),
            Player('Steph', claim=Courtier, night_info={
                1: Courtier.Choice(Vortox)
            }),
        ],
        day_events={
            1: [
                Doomsayer.Call(player=Tom, died=Josh),
                Slayer.Shot(player=Fraser, target=Steph, died=False),
                Doomsayer.Call(player=Steph, died=Oscar),
                Doomsayer.Call(player=Fraser, died=Aoife),
            ]
        },
        hidden_characters=[Vortox, Spy, ScarletWoman, Lunatic],
        hidden_self=[],
    )
    solutions = (
        (Librarian, Vortox, Lunatic, Mayor, Slayer, Dreamer, Clockmaker,
            ScarletWoman),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT13():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1gka3js/weekly_puzzle_13_clockblocking/

    You, Jasmine, Oscar, Tim, Sarah, Fraser, Aoife = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Investigator, night_info={
                1: Investigator.Ping(Sarah, Aoife, ScarletWoman)
            }),
            Player('Jasmine', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(3)
            }),
            Player('Oscar', claim=Librarian, night_info={
                1: Librarian.Ping(None)
            }),
            Player('Tim', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Oscar, Librarian)
            }),
            Player('Sarah', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(You, Oscar, demon=False),
                2: FortuneTeller.Ping(You, Jasmine, demon=False),
            }),
            Player('Fraser', claim=Slayer, day_info={
                2: Slayer.Shot(Oscar, died=False),
            }),
            Player('Aoife', claim=Recluse),
        ],
        day_events={1: Execution(Aoife, died=True)},
        night_deaths={2: Tim,},
        hidden_characters=[Imp, Baron, Spy, ScarletWoman, Poisoner, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Investigator, Clockmaker, Baron, Drunk, FortuneTeller, Imp, Recluse),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT14():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1gpo1xo/weekly_puzzle_14_new_super_marionette_bros/

    You, Danielle, Gwilym, Brett, Rob, Lav, Lydia = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Slayer),
            Player('Danielle', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Rob, Lav, Empath)
            }),
            Player('Gwilym', claim=Undertaker, night_info={
                2: Undertaker.Ping(You, Slayer)
            }),
            Player('Brett', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Danielle, Gwilym, demon=False)
            }),
            Player('Rob', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(0),
            }),
            Player('Lav', claim=Chef, night_info={
                1: Chef.Ping(1)
            }),
            Player('Lydia', claim=Investigator, night_info={
                1: Investigator.Ping(You, Danielle, Marionette)
            }),
        ],
        day_events={
            1: [
                Slayer.Shot(player=You, target=Lydia, died=False),
                Execution(You),
            ]
        },
        night_deaths={2: Brett},
        hidden_characters=[Imp, Poisoner, Spy, ScarletWoman, Marionette],
        hidden_self=[Marionette],
    )
    solutions = (
        (Slayer, Washerwoman, Undertaker, FortuneTeller, Empath, Imp, Poisoner),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT15():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1gv12ck/weekly_puzzle_15_wake_up_and_choose_violets

    You, Oscar, Sarah, Hannah, Fraser, Aoife, Adam, Jasmine = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Savant, day_info={
                1: Savant.Ping(
                    ExactlyN(N=3, args=[
                        IsInPlay(Clockmaker),
                        IsInPlay(Klutz),
                        IsInPlay(Juggler),
                        IsInPlay(Vortox),
                    ]),
                    LongestRowOfTownsfolk(5),
                )
            }),
            Player('Oscar', claim=Klutz),
            Player('Sarah', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: Savant,
                        Hannah: SnakeCharmer,
                        Fraser: Clockmaker,
                        Aoife: Seamstress,
                        Jasmine: SnakeCharmer,
                    })
                },
                night_info={2: Juggler.Ping(3)},
            ),
            Player('Hannah', claim=SnakeCharmer, night_info={
                1: [
                    SnakeCharmer.Choice(Sarah),
                    EvilTwin.Is(Jasmine),
                ],
                2: SnakeCharmer.Choice(Oscar),
                3: SnakeCharmer.Choice(Aoife),
            }),
            Player('Fraser', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(3)
            }),
            Player('Aoife', claim=Seamstress, night_info={
                1: Seamstress.Ping(Oscar, Hannah, same=False)
            }),
            Player('Adam', claim=Artist, day_info={
                1: Artist.Ping(
                    ~IsCharacter(You, Vortox)
                    & ~IsCharacter(Oscar, Vortox)
                    & ~IsCharacter(Sarah, Vortox)
                )
            }),
            Player('Jasmine', claim=SnakeCharmer, night_info={
                1: [
                    SnakeCharmer.Choice(Fraser),
                    EvilTwin.Is(Hannah),
                ],
                2: SnakeCharmer.Choice(Aoife),
                3: SnakeCharmer.Choice(Adam),
            }),
        ],
        day_events={
            1: Execution(You),
            2: [
                Execution(Oscar),
                Klutz.Choice(player=Oscar, choice=Sarah),
            ],
        },
        hidden_characters=[NoDashii, Vortox, EvilTwin, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Savant, Klutz, Juggler, SnakeCharmer, Clockmaker, Seamstress, Vortox,
            EvilTwin),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT16():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1h0f8se/weekly_puzzle_16_who_watches_the_watchmen/

    You, Olivia, Jasmine, Fraser, Oscar, Hannah, Sarah, Tim = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Saint),
            Player('Olivia', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(1),
            }),
            Player('Jasmine', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Hannah, Tim, demon=False),
                2: FortuneTeller.Ping(Olivia, Tim, demon=False),
                3: FortuneTeller.Ping(Sarah, Jasmine, demon=False),
            }),
            Player('Fraser', claim=NightWatchman, night_info={
                1: NightWatchman.Choice(Tim)
            }),
            Player('Oscar', claim=Recluse),
            Player('Hannah', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Oscar, Tim, Chef)
            }),
            Player('Sarah', claim=Investigator, night_info={
                1: Investigator.Ping(Olivia, Hannah, Poisoner)
            }),
            Player('Tim', claim=Chef, night_info={
                1: Chef.Ping(1),
            }),
        ],
        day_events={1: Execution(Hannah),  2: Execution(Fraser)},
        night_deaths={2: You, 3: Olivia},
        hidden_characters=[Imp, Poisoner, Spy, ScarletWoman, Baron, Drunk],
        hidden_self=[],
    )
    solutions = (
        (Saint, Empath, FortuneTeller, Poisoner, Imp, Washerwoman, Investigator,
            Chef),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT17():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1h5sgc7/weekly_puzzle_17_the_missing_piece/

    You, Adam, Steph, Fraser, Sarah, Sula, Hannah, Tom = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Puzzlemaster),
            Player('Adam', claim=Chef, night_info={
                1: Chef.Ping(0),
            }),
            Player('Steph', claim=Empath, night_info={
                1: Empath.Ping(0),
            }),
            Player('Fraser', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Hannah, Tom, demon=False),
                2: FortuneTeller.Ping(Tom, Fraser, demon=True),
                3: FortuneTeller.Ping(You, Sarah, demon=True),
            }),
            Player('Sarah', claim=Undertaker, night_info={
                2: Undertaker.Ping(Steph, Empath),
                3: Undertaker.Ping(Sula, Washerwoman),
            }),
            Player('Sula', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Sarah, Hannah, Undertaker)
            }),
            Player('Hannah', claim=Investigator, night_info={
                1: Investigator.Ping(Sarah, Fraser, ScarletWoman)
            }),
            Player('Tom', claim=Slayer),
        ],
        day_events={
            1: Execution(Steph),
            2: Execution(Sula),
            3: Execution(Sarah),
        },
        night_deaths={2: Adam, 3: Hannah},
        hidden_characters=[Imp, ScarletWoman],
        hidden_self=[],
    )
    solutions = (
        (Puzzlemaster, Imp, Empath, ScarletWoman, Undertaker, Washerwoman,
                Investigator, Slayer),
        (Puzzlemaster, Chef, Empath, Imp, Undertaker, Washerwoman,
                ScarletWoman, Slayer),
        (Puzzlemaster, Chef, Empath, ScarletWoman, Undertaker, Washerwoman,
                Imp, Slayer),
        (Puzzlemaster, Chef, Empath, ScarletWoman, Undertaker, Washerwoman,
                Investigator, Imp),
    )

    def condition(world: State):
        return world.players[You].character.puzzle_drunk == Steph

    return PuzzleDef(puzzle, solutions, solution_condition=condition)


def puzzle_NQT18():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1hb72qg/weekly_puzzle_18_starring_the_xaan/

    You, Steph, Fraser, Dan, Aoife, Tim, Olivia, Sarah = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Librarian, night_info={
                1: Librarian.Ping(Aoife, Tim, Drunk),
            }),
            Player('Steph', claim=Juggler,
                day_info={1: Juggler.Juggle({
                    Fraser: Leviathan,
                    Aoife: Balloonist,
                    Tim: Xaan,
                })},
                night_info={2: Juggler.Ping(2)},
            ),
            Player('Fraser', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Olivia),
                2: SnakeCharmer.Choice(Steph),
                3: SnakeCharmer.Choice(Aoife),
            }),
            Player('Dan', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Tim, Sarah, demon=False),
                2: FortuneTeller.Ping(Steph, Aoife, demon=False),
                3: FortuneTeller.Ping(Fraser, Olivia, demon=False),
            }),
            Player('Aoife', claim=Balloonist, night_info={
                1: Balloonist.Ping(Olivia),
                2: Balloonist.Ping(Aoife),
                3: Balloonist.Ping(You),
            }),
            Player('Tim', claim=Saint),
            Player('Olivia', claim=Investigator, night_info={
                1: Investigator.Ping(Fraser, Aoife, Xaan),
            }),
            Player('Sarah', claim=Recluse),
        ],
        hidden_characters=[Leviathan, Xaan, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Drunk, Juggler, Leviathan, FortuneTeller, Balloonist, Saint, Xaan,
            Recluse),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT19():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1hgdsmp/weekly_puzzle_19_he_could_be_you_he_could_be_me/

    You, Fraser, Oscar, Jasmine, Olivia, Matt, Sula, Aoife = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Librarian, night_info={
                1: Librarian.Ping(Fraser, Matt, Drunk)
            }),
            Player('Fraser', claim=Saint),
            Player('Oscar', claim=Recluse),
            Player('Jasmine', claim=Slayer),
            Player('Olivia', claim=Undertaker, night_info={
                2: Undertaker.Ping(You, Baron),
            }),
            Player('Matt', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Fraser, Saint)
            }),
            Player('Sula', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Fraser, Olivia, Undertaker)
            }),
            Player('Aoife', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(1),
            }),
        ],
        day_events={
            1: Execution(You),
            2: Slayer.Shot(player=Jasmine, target=Oscar, died=True),
        },
        night_deaths={2: Matt},
        hidden_characters=[Imp, Poisoner, Spy, Baron, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Librarian, Spy, Recluse, Slayer, Imp, Ravenkeeper, Washerwoman, Empath),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT20():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1hlgh1w/weekly_puzzle_20_the_three_wise_men/

    You, Caspar, Joseph, Melchior, Mary, Balthazar, Gabriel = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Investigator, night_info={
                1: Investigator.Ping(Mary, Gabriel, Baron)
            }),
            Player('Caspar', claim=VillageIdiot, night_info={
                1: VillageIdiot.Ping(Mary, is_evil=True),
                2: VillageIdiot.Ping(Joseph, is_evil=True),
            }),
            Player('Joseph', claim=Saint),
            Player('Melchior', claim=VillageIdiot, night_info={
                1: VillageIdiot.Ping(Balthazar, is_evil=True),
                2: VillageIdiot.Ping(Mary, is_evil=True),
            }),
            Player('Mary', claim=Virgin, day_info={
                1: UneventfulNomination(Balthazar)
            }),
            Player('Balthazar', claim=VillageIdiot, night_info={
                1: VillageIdiot.Ping(Joseph, is_evil=True),
                2: VillageIdiot.Ping(Caspar, is_evil=True),
            }),
            Player('Gabriel', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Balthazar, Drunk)
            }),
        ],
        day_events={1: Execution(You)},
        night_deaths={2: Gabriel},
        hidden_characters=[Imp, Baron, Spy, Poisoner, ScarletWoman, Drunk],
        hidden_self=[Drunk],
        allow_duplicate_tokens_in_bag=True,
    )
    solutions = (
        (Investigator, VillageIdiot, Saint, VillageIdiot, Baron, Imp, Drunk),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT21():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1hpqhai/weekly_puzzle_21_eight_jugglers_juggling/

    You, Fraser, Aoife, Josh, Tim, Matt, Olivia, Oscar = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Juggler,
                day_info={1: Juggler.Juggle({Matt: Goblin, Oscar: Goblin})},
                night_info={2: Juggler.Ping(0)},
            ),
            Player('Fraser', claim=Juggler,
                day_info={1: Juggler.Juggle({Olivia: Juggler, Oscar: Drunk})},
                night_info={2: Juggler.Ping(1)},
            ),
            Player('Aoife', claim=Juggler,
                day_info={1: Juggler.Juggle({Olivia: Leviathan, Oscar: Leviathan})},
                night_info={2: Juggler.Ping(0)},
            ),
            Player('Josh', claim=Juggler,
                day_info={1: Juggler.Juggle({Tim: Goblin, Oscar: Juggler})},
                night_info={2: Juggler.Ping(1)},
            ),
            Player('Tim', claim=Juggler,
                day_info={1: Juggler.Juggle({You: Leviathan, Josh: Juggler})},
                night_info={2: Juggler.Ping(0)},
            ),
            Player('Matt', claim=Juggler,
                day_info={1: Juggler.Juggle({Josh: Goblin, Tim: Juggler})},
                night_info={2: Juggler.Ping(0)},
            ),
            Player('Olivia', claim=Juggler,
                day_info={1: Juggler.Juggle({You: Juggler, Aoife: Drunk})},
                night_info={2: Juggler.Ping(2)},
            ),
            Player('Oscar', claim=Juggler,
                day_info={1: Juggler.Juggle({Josh: Goblin, Matt: Juggler})},
                night_info={2: Juggler.Ping(0)},
            ),
        ],
        hidden_characters=[Leviathan, Goblin, Drunk],
        hidden_self=[Drunk],
        allow_duplicate_tokens_in_bag=True,
    )
    solutions = (
        (Juggler, Juggler, Drunk, Juggler, Goblin, Juggler, Juggler, Leviathan),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT22():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1hvum3b/weekly_puzzle_22_one_in_the_chamber/

    You, Anna, Aoife, Sarah, Tim, Fraser, Oscar, Steph = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Chambermaid, night_info={
                1: Chambermaid.Ping(Anna, Steph, 2),
                2: Chambermaid.Ping(Tim, Steph, 0),
                3: Chambermaid.Ping(Tim, Steph, 1),
            }),
            Player('Anna', claim=Investigator, night_info={
                1: Investigator.Ping(Aoife, Steph, Baron),
            }),
            Player('Aoife', claim=Slayer, day_info={
                3: Slayer.Shot(Tim, died=False),
            }),
            Player('Sarah', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Steph, Washerwoman),
            }),
            Player('Tim', claim=Saint),
            Player('Fraser', claim=Recluse),
            Player('Oscar', claim=Librarian, night_info={
                1: Librarian.Ping(You, Sarah, Drunk),
            }),
            Player('Steph', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(You, Aoife, Chambermaid),
            }),
        ],
        day_events={1: Execution(Oscar), 2: Execution(Fraser)},
        night_deaths={2: Sarah, 3: Anna},
        hidden_characters=[Imp, Baron, Spy, Poisoner, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Drunk, Investigator, Slayer, Imp, Saint, Recluse, Librarian, Baron),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT23():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1i199yv/weekly_puzzle_23_goblincore/

    You, Hannah, Matt, Tim, Aoife, Fraser, Tom, Sula = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Chef, night_info={
                1: Chef.Ping(0),
            }),
            Player('Hannah', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Tom, Sula, Librarian),
            }),
            Player('Matt', claim=Investigator, night_info={
                1: Investigator.Ping(Aoife, Fraser, Goblin),
            }),
            Player('Tim', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Hannah, Tim, demon=False),
                2: FortuneTeller.Ping(Fraser, Sula, demon=True),
            }),
            Player('Aoife', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Matt, Investigator),
            }),
            Player('Fraser', claim=Goblin),
            Player('Tom', claim=Librarian, night_info={
                1: Librarian.Ping(Matt, Fraser, Lunatic),
            }),
            Player('Sula', claim=Slayer, day_info={
                2: Slayer.Shot(Matt, died=False),
            }),
        ],
        night_deaths={2: Aoife},
        hidden_characters=[Imp, Goblin, Lunatic],
        hidden_self=[],
    )
    solutions = (
        (Chef, Washerwoman, Investigator, FortuneTeller, Goblin, Lunatic,
            Librarian, Imp),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT24():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1i6m0ww/weekly_puzzle_24_the_ultimate_blunder/

    You, Olivia, Steph, Fraser, Sula, Oscar, Adam, Josh = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Investigator, night_info={
                1: Investigator.Ping(Olivia, Josh, Poisoner),
            }),
            Player('Olivia', claim=Klutz, day_info={
                2: Klutz.Choice(Adam),
            }),
            Player('Steph', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Steph, Adam, demon=False),
                2: FortuneTeller.Ping(Steph, Adam, demon=True),
            }),
            Player('Fraser', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Olivia, Sula, Virgin),
            }),
            Player('Sula', claim=Virgin),
            Player('Oscar', claim=Librarian, night_info={
                1: Librarian.Ping(You, Olivia, Klutz),
            }),
            Player('Adam', claim=Chef, night_info={
                1: Chef.Ping(1),
            }),
            Player('Josh', claim=Empath, night_info={
                1: Empath.Ping(1),
                2: Empath.Ping(0),
            }),
        ],
        day_events={
            1: [
                UneventfulNomination(nominator=Adam, player=Sula),
                Execution(You),
            ]
        },
        night_deaths={2: Olivia},
        hidden_characters=[Imp, Poisoner, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Investigator, Klutz, FortuneTeller, Washerwoman, Virgin, Librarian,
            Imp, Poisoner),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT26():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1ihl8vs/weekly_puzzle_26_a_major_problem/

    You, Olivia, Dan, Tom, Matthew, Josh, Sula, Fraser = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Empath, night_info={
                1: Empath.Ping(0)
            }),
            Player('Olivia', claim=Saint),
            Player('Dan', claim=Slayer, day_info={
                2: Slayer.Shot(Matthew, died=False),
            }),
            Player('Tom', claim=Recluse),
            Player('Matthew', claim=Librarian, night_info={
                1: Librarian.Ping(You, Josh, Drunk)
            }),
            Player('Josh', claim=Soldier),
            Player('Sula', claim=Undertaker, night_info={
                2: Undertaker.Ping(You, Empath),
                3: Undertaker.Ping(Dan, Slayer),
            }),
            Player('Fraser', claim=Chef, night_info={
                1: Chef.Ping(2)
            }),
        ],
        day_events={1: Execution(You), 2: Execution(Dan)},
        night_deaths={2: Josh, 3: Olivia},
        hidden_characters=[Imp, Poisoner, Spy, Baron, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Empath, Saint, Slayer, Imp, Poisoner, Soldier, Undertaker, Chef),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT28():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1iu1vxo/weekly_puzzle_28_a_study_in_scarlet/

    You, Matt, Fraser, Aoife, Adam, Oscar, Olivia, Sarah = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Chambermaid, night_info={
                1: Chambermaid.Ping(Adam, Sarah, 1)
            }),
            Player('Matt', claim=Juggler,
                day_info={1: Juggler.Juggle({Fraser: Undertaker, Oscar: NoDashii})},
                night_info={2: Juggler.Ping(2)},
            ),
            Player('Fraser', claim=Undertaker, night_info={
                2: Undertaker.Ping(Aoife, NoDashii)
            }),
            Player('Aoife', claim=Librarian, night_info={
                1: Librarian.Ping(Matt, Adam, Drunk),
            }),
            Player('Adam', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(4)
            }),
            Player('Oscar', claim=Empath, night_info={
                1: Empath.Ping(1),
                2: Empath.Ping(2),
                3: Empath.Ping(1),
            }),
            Player('Olivia', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Olivia, Sarah, demon=False),
                2: FortuneTeller.Ping(Olivia, Aoife, demon=False),
                3: FortuneTeller.Ping(Matt, Oscar, demon=False),
            }),
            Player('Sarah', claim=Oracle, night_info={
                2: Oracle.Ping(1)
            }),
        ],
        day_events={1: Execution(Adam), 2: Execution(Aoife)},
        night_deaths={2: You, 3: Sarah},
        hidden_characters=[Pukka, NoDashii, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Chambermaid, Drunk, ScarletWoman, Librarian, Clockmaker, Empath,
            NoDashii, Oracle),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT29():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1ixykmz/weekly_puzzle_29_a_dreamer_im_not_the_only_one/

    You, Jasmine, Adam, Sarah, Sula, Steph, Hannah, Fraser = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Dreamer, night_info={
                1: Dreamer.Ping(Jasmine, Dreamer, Poisoner),
            }),
            Player('Jasmine', claim=Dreamer, night_info={
                1: Dreamer.Ping(Sula, Drunk, Imp),
            }),
            Player('Adam', claim=Dreamer, night_info={
                1: Dreamer.Ping(Jasmine, Dreamer, Imp),
                2: Dreamer.Ping(Fraser, Dreamer, Imp),
            }),
            Player('Sarah', claim=Dreamer, night_info={
                1: Dreamer.Ping(Jasmine, Drunk, Poisoner),
                2: Dreamer.Ping(Adam, Drunk, Imp),
            }),
            Player('Sula', claim=Dreamer, night_info={
                1: Dreamer.Ping(Jasmine, Drunk, Poisoner),
                2: Dreamer.Ping(Hannah, Drunk, Poisoner),
            }),
            Player('Steph', claim=Dreamer, night_info={
                1: Dreamer.Ping(Jasmine, Drunk, Imp),
                2: Dreamer.Ping(Sula, Dreamer, Poisoner),
            }),
            Player('Hannah', claim=Dreamer, night_info={
                1: Dreamer.Ping(Adam, Drunk, Poisoner),
                2: Dreamer.Ping(Sula, Drunk, Imp),
            }),
            Player('Fraser', claim=Dreamer, night_info={
                1: Dreamer.Ping(Hannah, Drunk, Imp),
                2: Dreamer.Ping(Jasmine, Drunk, Poisoner),
            }),
        ],
        day_events={1: Execution(Jasmine)},
        night_deaths={2: You},
        hidden_characters=[Imp, Poisoner, Drunk],
        hidden_self=[Drunk],
        allow_duplicate_tokens_in_bag=True,
    )
    solutions = (
        (Dreamer, Poisoner, Imp, Dreamer, Dreamer, Dreamer, Drunk, Dreamer),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT30a():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1j46gtl/weekly_puzzle_30_which_is_the_atheist_game/

    Finn, Louisa, Shan, Ben, Owen, Lydia = range(6)
    puzzle = Puzzle(
        players=[
            Player('Finn', claim=Atheist),
            Player('Louisa', claim=Knight, night_info={
                1: Knight.Ping(Lydia, Shan)
            }),
            Player('Shan', claim=Artist, day_info={
                1: Artist.Ping(IsCharacter(Louisa, Drunk))
            }),
            Player('Ben', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(3),
            }),
            Player('Owen', claim=Noble, night_info={
                1: Noble.Ping(Lydia, Louisa, Shan),
            }),
            Player('Lydia', claim=Seamstress, night_info={
                1: Seamstress.Ping(Finn, Ben, same=True)
            }),
        ],
        hidden_characters=[Imp, Spy, Drunk],
        player_zero_is_you=False,
        hidden_self=[],
    )
    solutions = (
        (Drunk, Spy, Artist, Clockmaker, Imp, Seamstress),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT30b():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1j46gtl/weekly_puzzle_30_which_is_the_atheist_game/

    Lav, Oli, Callum, Sarah, Max, Erika = range(6)
    puzzle = Puzzle(
        players=[
            Player('Lav', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(3),
            }),
            Player('Oli', claim=Atheist),
            Player('Callum', claim=Knight, night_info={
                1: Knight.Ping(Lav, Max)
            }),
            Player('Sarah', claim=Seamstress, night_info={
                1: Seamstress.Ping(Oli, Callum, same=True)
            }),
            Player('Max', claim=Artist, day_info={
                1: Artist.Ping(IsCharacter(Erika, Drunk))
            }),
            Player('Erika', claim=Noble, night_info={
                1: Noble.Ping(Lav, Callum, Sarah),
            }),
        ],
        hidden_characters=[Imp, Spy, Drunk],
        player_zero_is_you=False,
        hidden_self=[],
    )
    solutions = ((Clockmaker, Atheist, Knight, Seamstress, Artist, Noble),)
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT31():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1j8ub5q/weekly_puzzle_31_no_your_other_left/

    You, Aoife, Tim, Adam, Fraser, Sarah, Olivia = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Chef, night_info={
                1: Chef.Ping(1),
            }),
            Player('Aoife', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(1),
                3: Empath.Ping(1),
            }),
            Player('Tim', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Olivia, Imp),
            }),
            Player('Adam', claim=Investigator, night_info={
                1: Investigator.Ping(Aoife, Fraser, Spy),
            }),
            Player('Fraser', claim=Recluse),
            Player('Sarah', claim=Undertaker, night_info={
                2: Undertaker.Ping(You, Spy),
            }),
            Player('Olivia', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Aoife, Tim, demon=False),
                2: FortuneTeller.Ping(Aoife, Olivia, demon=False),
            }),
        ],
        day_events={1: Execution(You), 2: Execution(Sarah)},
        night_deaths={2: Tim, 3: Olivia},
        hidden_characters=[Imp, Poisoner, Spy, Baron, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Chef, Empath, Drunk, Imp, Recluse, Baron, FortuneTeller),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT32():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1je8z17/weekly_puzzle_32_prepare_for_juggle_and_make_it/

    You, Matthew, Olivia, Sula, Dan, Fraser, Jasmine, Tim = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Dreamer, night_info={
                1: Dreamer.Ping(Sula, Drunk, Imp),
            }),
            Player('Matthew', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: Imp,
                        Dan: Drunk,
                        Jasmine: Baron,
                        Tim: FortuneTeller,
                    })
                },
                night_info={2: Juggler.Ping(0)},
            ),
            Player('Olivia', claim=Recluse),
            Player('Sula', claim=Empath, night_info={
                1: Empath.Ping(1),
                2: Empath.Ping(1),
                3: Empath.Ping(0),
            }),
            Player('Dan', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: Dreamer,
                        Fraser: Poisoner,
                        Tim: Baron,
                    })
                },
                night_info={2: Juggler.Ping(0)},
            ),
            Player('Fraser', claim=Saint),
            Player('Jasmine', claim=Undertaker, night_info={
                2: Undertaker.Ping(You, Dreamer),
                3: Undertaker.Ping(Dan, Juggler),
            }),
            Player('Tim', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Matthew, Fraser, demon=False),
            }),
        ],
        day_events={1: Execution(You), 2: Execution(Dan)},
        night_deaths={2: Tim, 3: Fraser},
        hidden_characters=[Imp, Poisoner, Baron, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Dreamer, Poisoner, Imp, Empath, Juggler, Saint, Undertaker,
            FortuneTeller),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT33():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1jl7cuv/weekly_puzzle_33_twice_is_coincidence_thrice_is/

    You, Olivia, Jasmine, Hannah, Tom, Oscar, Sula, Fraser = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Empath, night_info={
                1: Empath.Ping(0),
            }),
            Player('Olivia', claim=Recluse),
            Player('Jasmine', claim=Ravenkeeper, night_info={
                3: Ravenkeeper.Ping(Hannah, Washerwoman),
            }),
            Player('Hannah', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Sula, Fraser, Investigator),
            }),
            Player('Tom', claim=Librarian, night_info={
                1: Librarian.Ping(Olivia, Sula, Saint),
            }),
            Player('Oscar', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Sula, Fraser, demon=False),
                2: FortuneTeller.Ping(Tom, Sula, demon=False),
                3: FortuneTeller.Ping(Hannah, Tom, demon=False),
            }),
            Player('Sula', claim=Saint),
            Player('Fraser', claim=Investigator, night_info={
                1: Investigator.Ping(You, Jasmine, Poisoner),
            }),
        ],
        day_events={1: Execution(You), 2: Execution(Fraser)},
        night_deaths={2: Olivia, 3: Jasmine},
        hidden_characters=[Imp, Poisoner, Baron, Spy, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Empath, Recluse, Ravenkeeper, Washerwoman, Imp, FortuneTeller,
            Poisoner, Investigator),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT34():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1joxqgy/weekly_puzzle_34_the_vortox_conjecture/
    You, Fraser, Steph, Sula, Sarah, Josh, Aoife = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Mathematician, night_info={
                1: Mathematician.Ping(1),
                2: Mathematician.Ping(0),
            }),
            Player('Fraser', claim=Sage, night_info={
                2: Sage.Ping(Sarah, Josh),
            }),
            Player('Steph', claim=Artist, day_info={
                1: Artist.Ping(IsCharacter(Aoife, NoDashii)),
            }),
            Player('Sula', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(3),
            }),
            Player('Sarah', claim=Seamstress, night_info={
                1: Seamstress.Ping(Steph, Aoife, same=True),
            }),
            Player('Josh', claim=Juggler,
                day_info={1: Juggler.Juggle({Steph: Artist, Sula: Clockmaker})},
                night_info={2: Juggler.Ping(0)},
            ),
            Player('Aoife', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Josh),
            }),
        ],
        day_events={
            1: [
                Dies(player=Steph, after_nominating=True),
                Execution(Aoife),
            ]
        },
        night_deaths={2: Fraser},
        hidden_characters=[NoDashii, Vortox, Witch],
        hidden_self=[],
    )
    solutions = (
        (Mathematician, Sage, Artist, Vortox, Witch, Juggler, SnakeCharmer),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT35():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1jv7zh2/weekly_puzzle_35_typhon_season/

    You, Tim, Sula, Fraser, Oscar, Olivia, Sarah, Jasmine = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Librarian, night_info={
                1: Librarian.Ping(Sula, Oscar, Drunk),
            }),
            Player('Tim', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(4),
            }),
            Player('Sula', claim=Undertaker, night_info={
                2: Undertaker.Ping(You, Spy),
            }),
            Player('Fraser', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Sula, Oscar, demon=False),
                2: FortuneTeller.Ping(Sarah, Jasmine, demon=False),
            }),
            Player('Oscar', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Sula, Imp),
            }),
            Player('Olivia', claim=Saint),
            Player('Sarah', claim=Investigator, night_info={
                1: Investigator.Ping(Olivia, Jasmine, Spy),
            }),
            Player('Jasmine', claim=Empath, night_info={
                1: Empath.Ping(2),
                2: Empath.Ping(2),
            }),

        ],
        day_events={1: Execution(You)},
        night_deaths={2: Oscar},
        hidden_characters=[Imp, LordOfTyphon, Poisoner, Spy, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Librarian, Clockmaker, Undertaker, FortuneTeller, Spy, LordOfTyphon,
            Poisoner, Drunk),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT36():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1k1exb7/weekly_puzzle_36_what_is_your_weapon_of_choice/

    You, Steph, Adam, Josh, Sula, Olivia, Fraser, Oscar = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Empath, night_info={
                1: Empath.Ping(1),
            }),
            Player('Steph', claim=Saint),
            Player('Adam', claim=Slayer, day_info={
                3: Slayer.Shot(Sula, died=False),
            }),
            Player('Josh', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Adam, ScarletWoman),
            }),
            Player('Sula', claim=Investigator, night_info={
                1: Investigator.Ping(Steph, Josh, Spy),
            }),
            Player('Olivia', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Josh, Oscar, demon=False),
                2: FortuneTeller.Ping(Adam, Oscar, demon=False),
            }),
            Player('Fraser', claim=Recluse),
            Player('Oscar', claim=Slayer, day_info={
                2: Slayer.Shot(Steph, died=False),
            }),
        ],
        day_events={1: Execution(You), 2: Execution(Oscar)},
        night_deaths={2: Josh, 3: Olivia},
        hidden_characters=[Imp, Poisoner, Spy, Baron, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Empath, Saint, Slayer, Ravenkeeper, Investigator, FortuneTeller, Imp,
            Poisoner),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT37():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1k7n8hi/weekly_puzzle_37_new_super_marionette_bros_u/

    You, Matt, Steph, Adam, Sula, Aoife, Fraser, Jasmine = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Undertaker, night_info={
                2: Undertaker.Ping(Matt, Spy),
                3: Undertaker.Ping(Aoife, Marionette),
            }),
            Player('Matt', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(You, Fraser, Undertaker),
            }),
            Player('Steph', claim=Chef, night_info={
                1: Chef.Ping(1),
            }),
            Player('Adam', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Fraser, Empath),
            }),
            Player('Sula', claim=Librarian, night_info={
                1: Librarian.Ping(Jasmine, Steph, Drunk),
            }),
            Player('Aoife', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(You, Jasmine, demon=True),
                2: FortuneTeller.Ping(Jasmine, Sula, demon=False),
            }),
            Player('Fraser', claim=Empath, night_info={
                1: Empath.Ping(1),
                2: Empath.Ping(1),
                3: Empath.Ping(1),
            }),
            Player('Jasmine', claim=Imp),
        ],
        day_events={1: Execution(Matt), 2: Execution(Aoife)},
        night_deaths={2: Adam, 3: Sula},
        hidden_characters=[Imp, Poisoner, Spy, ScarletWoman, Marionette, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Undertaker, Washerwoman, Chef, Drunk, Librarian, FortuneTeller, Imp,
            Poisoner),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT38():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1kccbp9/weekly_puzzle_38_snakes_on_a_plane/

    You, Hannah, Dan, Adam, Tim, Fraser, Sula, Matt = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Recluse),
            Player('Hannah', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(1),
                3: Empath.Ping(1),
            }),
            Player('Dan', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Fraser, Poisoner),
            }),
            Player('Adam', claim=Investigator, night_info={
                1: Investigator.Ping(Tim, Sula, Baron),
            }),
            Player('Tim', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Matt),
                2: SnakeCharmer.Choice(Sula),
                3: SnakeCharmer.Choice(Hannah),
            }),
            Player('Fraser', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Sula),
                2: SnakeCharmer.Choice(Hannah),
                3: SnakeCharmer.Choice(Adam),
            }),
            Player('Sula', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(You, Tim, False),
                2: FortuneTeller.Ping(Fraser, Matt, False),
            }),
            Player('Matt', claim=Saint),
        ],
        day_events={1: Execution(You), 2: Execution(Sula)},
        night_deaths={2: Dan, 3: Matt},
        hidden_characters=[Imp, Baron, Spy, Poisoner, ScarletWoman, Drunk],
        hidden_self=[],
    )
    solutions = (
        (Recluse, Drunk, Imp, Investigator, Baron, SnakeCharmer, FortuneTeller,
            Saint),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT38_alt():
    # This version of NQT Puzzle 38 was posted to the discord, but not Reddit
    # once it was discovered that there is an unintended second solution that
    # relies on the Mathematician's counting of Philosophers waking to abilities
    # they never gained due to being poisoned on the night they choose.
    # https://discord.com/channels/569683781800296501/854891541969109033/1367073812063191081

    You, Sarah, Hannah, Jasmine, Josh, Dan, Aoife, Fraser = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Empath, night_info={
                1: Empath.Ping(0),
            }),
            Player('Sarah', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(3)
            }),
            Player('Hannah', claim=Philosopher, night_info={
                1: [
                    Philosopher.Choice(Chambermaid),
                    Chambermaid.Ping(Aoife, Fraser, 1),
                ],
                2: Chambermaid.Ping(Josh, Fraser, 2),
            }),
            Player('Jasmine', claim=Juggler,
                day_info={1: Juggler.Juggle({Hannah: Vortox, Josh: NoDashii})},
                night_info={2: Juggler.Ping(2)}
            ),
            Player('Josh', claim=Chef, night_info={
                1: Chef.Ping(1)
            }),
            Player('Dan', claim=Mathematician, night_info={
                1: Mathematician.Ping(2),
                2: Mathematician.Ping(1),
            }),
            Player('Aoife', claim=Chambermaid, night_info={
                1: Chambermaid.Ping(Hannah, Josh, 2),
            }),
            Player('Fraser', claim=Oracle, night_info={
                2: Oracle.Ping(2)
            }),
        ],
        day_events={1: [
            Dies(player=You, after_nominating=True),
            Execution(Aoife),
        ]},
        night_deaths={2: Sarah},
        hidden_characters=[NoDashii, Vortox, Witch, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Empath, Clockmaker, Philosopher, Juggler, Chef, Vortox, Drunk, Witch),
        (Empath, Clockmaker, Philosopher, NoDashii, Chef, Mathematician, Witch,
            Drunk)
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT39():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1kg6y94/weekly_puzzle_39_squid_game/

    You, Jasmine, Matt, Aoife, Fraser, Tom, Sula, Hannah = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Oracle, night_info={
                2: Oracle.Ping(1),
            }),
            Player('Jasmine', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: Witch,
                        Aoife: Witch,
                        Tom: Witch,
                        Fraser: Sage,
                        Hannah: Klutz,
                    })
                },
                night_info={2: Juggler.Ping(3)}
            ),
            Player('Matt', claim=Philosopher, night_info={
                1: [
                    Philosopher.Choice(Seamstress),
                    Seamstress.Ping(Aoife, Tom, same=False),
                ]
            }),
            Player('Aoife', claim=Seamstress, night_info={
                1: Seamstress.Ping(Matt, Hannah, same=False)
            }),
            Player('Fraser', claim=Sage, night_info={
                2: Sage.Ping(Jasmine, Matt)
            }),
            Player('Tom', claim=Artist, day_info={
                1: Artist.Ping(
                    IsCharacter(Jasmine, Mutant)
                    | IsCharacter(Matt, Mutant)
                    | IsCharacter(Aoife, Mutant)
                )
            }),
            Player('Sula', claim=Mathematician, night_info={
                1: Mathematician.Ping(0),
                2: Mathematician.Ping(1),
            }),
            Player('Hannah', claim=Klutz),
        ],
        day_events={
            1: [
                Dies(player=Tom, after_nominating=True),
                Execution(Aoife),
            ],
            2: Execution(Sula)
        },
        night_deaths={2: Fraser, 3: You},
        hidden_characters=[NoDashii, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Oracle, NoDashii, Mutant, Seamstress, Sage, Artist,
            Mathematician, Witch),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT40():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1klqy8j/weekly_puzzle_40_nine_lives/

    You, Matthew, Steph, Jasmine, Hannah, Fraser, Tim, Josh, Adam = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Investigator, night_info={
                1: Investigator.Ping(Steph, Fraser, ScarletWoman),
            }),
            Player('Matthew', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Tim, Josh, demon=False),
                2: FortuneTeller.Ping(Hannah, Tim, demon=False),
                3: FortuneTeller.Ping(You, Matthew, demon=True),
            }),
            Player('Steph', claim=Recluse),
            Player('Jasmine', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Tim, Adam, Empath),
            }),
            Player('Hannah', claim=Saint),
            Player('Fraser', claim=Librarian, night_info={
                1: Librarian.Ping(Jasmine, Hannah, Drunk),
            }),
            Player('Tim', claim=Empath, night_info={
                1: Empath.Ping(2),
                2: Empath.Ping(1),
            }),
            Player('Hannah', claim=Butler),
            Player('Adam', claim=Slayer, day_info={
                3: Slayer.Shot(Matthew, died=False),
            }),
        ],
        day_events={1: Execution(Josh), 2: Execution(Jasmine)},
        night_deaths={2: Fraser, 3: Tim},
        hidden_characters=[Imp, Poisoner, Spy, ScarletWoman, Baron, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Investigator, FortuneTeller, Recluse, Drunk, Saint, Librarian, Baron,
            Butler, Imp),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT41():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1kqfgch/weekly_puzzle_41_in_which_you_might_be_the_lunatic/

    You, Amelia, Edd, Riley, Josef, Gina, Katharine, Chris = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Imp),
            Player('Amelia', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Edd, Josef, False),
                2: FortuneTeller.Ping(Josef, You, False),
                3: FortuneTeller.Ping(Amelia, You, False),
            }),
            Player('Edd', claim=Seamstress, night_info={
                1: Seamstress.Ping(Katharine, Chris, same=True),
            }),
            Player('Riley', claim=Slayer, day_info={
                1: Slayer.Shot(Katharine, died=False),
            }),
            Player('Josef', claim=Chef, night_info={
                1: Chef.Ping(1),
            }),
            Player('Gina', claim=Noble, night_info={
                1: Noble.Ping(Edd, Riley, Chris),
            }),
            Player('Katharine', claim=PoppyGrower),
            Player('Chris', claim=Artist, day_info={
                1: Artist.Ping(~IsCategory(Riley, Townsfolk)),
            }),
        ],
        day_events={
            1: [
                Dies(after_nominating=True, player=Gina),
                Execution(Riley),
            ],
            2: Execution(Edd)
        },
        night_deaths={2: Chris, 3: Josef},
        hidden_characters=[Imp, Witch, Drunk, Lunatic],
        hidden_self=[Imp, Lunatic],
    )
    solutions = (
        (Lunatic, FortuneTeller, Seamstress, Slayer, Chef, Noble, Witch, Imp),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT42():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1kwr1mx/weekly_puzzle_42_life_the_universe_and_everything/

    You, Adam, Oscar, Hannah, Matthew, Jasmine, Fraser, Sula = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Philosopher, night_info={
                1: [
                    Philosopher.Choice(Empath),
                    Empath.Ping(0),
                ],
            }),
            Player('Adam', claim=Artist, day_info={
                1: Artist.Ping(
                    WidowPoisoned(Oscar)
                    | WidowPoisoned(Hannah)
                    | WidowPoisoned(Jasmine)
                )
            }),
            Player('Oscar', claim=Empath, night_info={
                1: Empath.Ping(1),
                2: Empath.Ping(0),
            }),
            Player('Hannah', claim=Undertaker, night_info={
                2: Undertaker.Ping(You, Baron),
                3: Undertaker.Ping(Oscar, Empath),
            }),
            Player('Matthew', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Fraser, Matthew, demon=True),
                2: FortuneTeller.Ping(Oscar, Sula, demon=True),
                3: FortuneTeller.Ping(Hannah, Sula, demon=True),
            }),
            Player('Jasmine', claim=Recluse),
            Player('Fraser', claim=Juggler,
                day_info={1: Juggler.Juggle({You: Philosopher, Matthew: Imp})},
                night_info={
                    1: Widow.InPlay(),
                    2: Juggler.Ping(1)
                }
            ),
            Player('Sula', claim=Saint),
        ],
        day_events={1: Execution(You), 2: Execution(Oscar)},
        night_deaths={2: Adam, 3: Jasmine},
        hidden_characters=[Imp, Baron, Widow, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Philosopher, Artist, Empath, Undertaker, Widow, Imp, Juggler, Saint),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT43():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1kz0kf2/weekly_puzzle_43_too_many_cooks/

    You, Anna, Josh, Tom, Sarah, Matthew, Fraser, Steph = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Steph, Drunk),
            }),
            Player('Anna', claim=Investigator, night_info={
                1: Investigator.Ping(Josh, Sarah, ScarletWoman),
            }),
            Player('Josh', claim=Chef, night_info={
                1: Chef.Ping(2),
            }),
            Player('Tom', claim=Chef, night_info={
                1: Chef.Ping(1),
            }),
            Player('Sarah', claim=Recluse),
            Player('Matthew', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Tom, Fraser, demon=False),
                2: FortuneTeller.Ping(Josh, Matthew, demon=False),
            }),
            Player('Fraser', claim=Empath, night_info={
                1: Empath.Ping(0),
            }),
            Player('Steph', claim=Saint),
        ],
        day_events={1: Execution(Fraser), 2: Execution(Matthew)},
        night_deaths={2: You, 3: Steph},
        hidden_characters=[Imp, Poisoner, Spy, ScarletWoman, Baron, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Drunk, Imp, Baron, Chef, Recluse, FortuneTeller, Empath, Saint),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT44():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1lamap3/weekly_puzzle_44_trouble_homebrewing/

    You, Olivia, Sarah, Tim, Fraser, Steph, Matt, Dan = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        Matt: Leviathan,
                        Olivia: ScarletWoman,
                    }
                )},
                night_info={2: Juggler.Ping(0)},
            ),
            Player('Olivia', claim=Chef, night_info={
                1: Chef.Ping(0),
            }),
            Player('Sarah', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Tim, Dan, demon=False),
                2: FortuneTeller.Ping(Tim, Fraser, demon=False),
                3: FortuneTeller.Ping(You, Steph, demon=True),
            }),
            Player('Tim', claim=Noble, night_info={
                1: Noble.Ping(You, Olivia, Fraser),
            }),
            Player('Fraser', claim=Shugenja, night_info={
                1: Shugenja.Ping(clockwise=False),
            }),
            Player('Steph', claim=Investigator, night_info={
                1: Investigator.Ping(Fraser, Matt, ScarletWoman),
            }),
            Player('Matt', claim=Progidy, night_info={
                1: Progidy.Ping(Dan, Tim),
                2: Progidy.Ping(Sarah, Dan),
                3: Progidy.Ping(Sarah, Steph),
            }),
            Player('Dan', claim=Progidy, night_info={
                1: Progidy.Ping(Steph, Olivia),
                2: Progidy.Ping(Fraser, Matt),
                3: Progidy.Ping(Steph, Fraser),
            }),
        ],
        hidden_characters=[Leviathan, ScarletWoman, Drunk],
        hidden_self=[Drunk],
        allow_duplicate_tokens_in_bag=True,
    )
    solutions = (
        (Juggler, Leviathan, FortuneTeller, Drunk, ScarletWoman, Investigator,
            Progidy, Progidy),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT44_alt():
    # Unreleased Solar/Lunar Prodigy puzzle, because it has unintended solutions

    You, Fraser, Sula, Adam, Oscar, Jasmine, Anna, Steph = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Oscar, Steph, Shugenja),
            }),
            Player('Fraser', claim=Progidy, night_info={
                1: Progidy.Ping(Adam, Anna),
                2: Progidy.Ping(Anna, You),
            }),
            Player('Sula', claim=Progidy, night_info={
                1: Progidy.Ping(Steph, You),
                2: Progidy.Ping(Fraser, Steph),
            }),
            Player('Adam', claim=Knight, night_info={
                1: Knight.Ping(Sula, Steph),
            }),
            Player('Oscar', claim=Shugenja, night_info={
                1: Shugenja.Ping(clockwise=False),
            }),
            Player('Jasmine', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(3),
            }),
            Player('Anna', claim=Noble, night_info={
                1: Noble.Ping(Fraser, Adam, Jasmine),
            }),
            Player('Step', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: Leviathan,
                        Fraser: Leviathan,
                        Oscar: Leviathan,
                        Sula: Drunk,
                    }
                )},
                night_info={2: Juggler.Ping(0)},
            ),
        ],
        hidden_characters=[Leviathan, ScarletWoman, Drunk],
        hidden_self=[Drunk],
        allow_duplicate_tokens_in_bag=True,
    )
    solutions = (
        (Washerwoman, Drunk, Progidy, Leviathan, Shugenja, Clockmaker,
            ScarletWoman, Juggler),
        (Washerwoman, Drunk, Progidy, ScarletWoman, Shugenja, Clockmaker,
            Leviathan, Juggler),
        (Washerwoman, Progidy, ScarletWoman, Knight, Shugenja, Drunk,
            Leviathan, Juggler),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT45a():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1lgua6n/weekly_puzzle_45_featuring_a_cursed_hermit_combo/

    Hermit.set_outsiders(Saint, Recluse, Drunk)

    You, Ben, Louisa, Marc, Julia, Eliz, Shan, Laura = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Ben, Empath)
            }),
            Player('Ben', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(0),
                3: Empath.Ping(0),
            }),
            Player('Louisa', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(You, Julia, demon=False),
                2: FortuneTeller.Ping(Ben, Shan, demon=False),
            }),
            Player('Marc', claim=Investigator, night_info={
                1: Investigator.Ping(Julia, Eliz, ScarletWoman)
            }),
            Player('Julia', claim=Chef, night_info={
                1: Chef.Ping(1)
            }),
            Player('Eliz', claim=Investigator, night_info={
                1: Investigator.Ping(Marc, Julia, ScarletWoman)
            }),
            Player('Shan', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Julia, Laura, Chef)
            }),
            Player('Laura', claim=Slayer, day_info={
                3: Slayer.Shot(Ben, died=False),
            }),
        ],
        day_events={1: Execution(Eliz), 2: Execution(Louisa)},
        night_deaths={2: You, 3: Julia},
        hidden_characters=[Imp, ScarletWoman, Spy, Drunk, Hermit],
        hidden_self=[Drunk, Hermit],
    )
    solutions = (
        (Ravenkeeper, Empath, Drunk, Investigator, Chef, ScarletWoman, Imp,
            Slayer),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT45b():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1lgua6n/weekly_puzzle_45_featuring_a_cursed_hermit_combo/

    Hermit.set_outsiders(Saint, Recluse, Drunk)

    You, Tim, Adam, Dan, Oscar, Sula, Sarah, Fraser = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Slayer, day_info={
                2: Slayer.Shot(Adam, died=False),
            }),
            Player('Tim', claim=Undertaker, night_info={
                2: Undertaker.Ping(Dan, Drunk),
                3: Undertaker.Ping(Fraser, Chef),
            }),
            Player('Adam', claim=Investigator, night_info={
                1: Investigator.Ping(Tim, Dan, ScarletWoman)
            }),
            Player('Dan', claim=Empath, night_info={
                1: Empath.Ping(1),
            }),
            Player('Oscar', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Adam, Investigator),
            }),
            Player('Sula', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Tim, Fraser, Undertaker)
            }),
            Player('Sarah', claim=Investigator, night_info={
                1: Investigator.Ping(Tim, Fraser, Spy)
            }),
            Player('Fraser', claim=Chef, night_info={
                1: Chef.Ping(1)
            }),
        ],
        day_events={1: Execution(Dan), 2: Execution(Fraser)},
        night_deaths={2: Oscar, 3: You},
        hidden_characters=[Imp, ScarletWoman, Spy, Drunk, Hermit],
        hidden_self=[Drunk, Hermit],
    )
    solutions = (
        (Slayer, Hermit, Spy, Empath, Ravenkeeper, Imp, Investigator, Chef),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT46():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1lk83yb/weekly_puzzle_46_the_princess_diaries/

    You, Matthew, Fraser, Adam, Aoife, Jasmine, Josh = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(3),
            }),
            Player('Matthew', claim=Exorcist, night_info={
                2: Exorcist.Choice(Jasmine),
                3: Exorcist.Choice(Aoife),
            }),
            Player('Fraser', claim=Investigator, night_info={
                1: Investigator.Ping(Aoife, Jasmine, Poisoner),
            }),
            Player('Adam', claim=Chambermaid, night_info={
                1: Chambermaid.Ping(Fraser, Josh, 2),
                2: Chambermaid.Ping(Matthew, Aoife, 2),
            }),
            Player('Aoife', claim=Gossip, day_info={
                1: Gossip.Gossip(IsCategory(Adam, Townsfolk)),
                2: Gossip.Gossip(IsCategory(Matthew, Demon)),
            }),
            Player('Jasmine', claim=Princess),
            Player('Josh', claim=Gambler, night_info={
                2: Gambler.Gamble(Aoife, Gossip),
                3: Gambler.Gamble(Matthew, Imp),
            }),
        ],
        day_events={
            1: [
                UneventfulNomination(player=You, nominator=Jasmine),
                Execution(You),
            ],
            2: Execution(Adam),
        },
        night_deaths={2: Fraser, 3: Jasmine},
        hidden_characters=[Imp, Poisoner],
        hidden_self=[],
        allow_killing_dead_players=False,
    )
    solutions = (
        (Clockmaker, Exorcist, Investigator, Poisoner, Gossip, Princess, Imp),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT47():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1lq1bt7/weekly_puzzle_47_we_have_evil_twin_at_home/

    You, Olivia, Steph, Josh, Sula, Oscar, Jasmine, Tom, Fraser = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Recluse),
            Player('Olivia', claim=Investigator, night_info={
                1: Investigator.Ping(Josh, Tom, Baron)
            }),
            Player('Steph', claim=Undertaker, night_info={
                2: Undertaker.Ping(You, Recluse),
                3: Undertaker.Ping(Jasmine, Washerwoman),
                4: Undertaker.Ping(Tom, Drunk),
            }),
            Player('Josh', claim=Saint),
            Player('Sula', claim=Saint),
            Player('Oscar', claim=Butler),
            Player('Jasmine', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Josh, Tom, Chef)
            }),
            Player('Tom', claim=Chef, night_info={
                1: Chef.Ping(0)
            }),
            Player('Fraser', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Olivia, Investigator)
            }),
        ],
        day_events={1: Execution(You), 2: Execution(Jasmine), 3: Execution(Tom)},
        night_deaths={2: Fraser, 3: Oscar, 4: Olivia},
        hidden_characters=[Imp, Poisoner, Spy, Baron, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Recluse, Investigator, Drunk, Baron, Saint, Butler, Washerwoman, Chef,
            Imp),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT48():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1ltxd8a/weekly_puzzle_48_solving_for_x/

    You, Matthew, Olivia, Jasmine, Fraser, Sula, Dan, Tom = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Mathematician, night_info={
                1: Mathematician.Ping(1),
                2: Mathematician.Ping(0),
                3: Mathematician.Ping(1),
            }),
            Player('Matthew', claim=Chambermaid, night_info={
                1: Chambermaid.Ping(Olivia, Jasmine, 2),
                2: Chambermaid.Ping(Olivia, Dan, 2),
                3: Chambermaid.Ping(Olivia, Fraser, 0),
            }),
            Player('Olivia', claim=VillageIdiot, night_info={
                1: VillageIdiot.Ping(Tom, is_evil=True),
                2: VillageIdiot.Ping(Matthew, is_evil=True),
                3: VillageIdiot.Ping(Dan, is_evil=False),
            }),
            Player('Jasmine', claim=VillageIdiot, night_info={
                1: VillageIdiot.Ping(Tom, is_evil=False),
                2: VillageIdiot.Ping(Fraser, is_evil=False),
                3: VillageIdiot.Ping(Matthew, is_evil=True),
            }),
            Player('Fraser', claim=Juggler,
                day_info={1: Juggler.Juggle({Olivia: VillageIdiot, Sula: Golem})},
                night_info={2: Juggler.Ping(0)}
            ),
            Player('Sula', claim=Golem),
            Player('Dan', claim=Puzzlemaster, day_info={
                3: Puzzlemaster.Ping(guess=Tom, demon=Matthew),
            }),
            Player('Tom', claim=Artist, day_info={
                3: Artist.Ping(
                    IsCharacter(Jasmine, Poisoner)
                    | IsCharacter(Fraser, Poisoner)
                    | IsCharacter(Dan, Poisoner)
                )
            }),
        ],
        day_events={3: Dies(player=Tom, after_nominated_by=Sula)},
        night_deaths={},
        hidden_characters=[Leviathan, Xaan, Poisoner],
        hidden_self=[],
        allow_duplicate_tokens_in_bag=True,
    )
    solutions = (
        (Mathematician, Chambermaid, VillageIdiot, Leviathan, Juggler, Golem,
            Puzzlemaster, Xaan),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT49():
    # https://www.reddit.com/r/botc/comments/1lzoqct/weekly_puzzle_49_bastille_day/
    # (I.e., the one that saved the subreddit).

    You, Sula, Matthew, Adam, Tom, Oscar, Fraser, Anna = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Matthew, Tom, Empath)
            }),
            Player('Sula', claim=Librarian, night_info={
                1: Librarian.Ping(You, Matthew, Drunk)
            }),
            Player('Matthew', claim=Chef, night_info={
                1: Chef.Ping(1)
            }),
            Player('Adam', claim=Recluse),
            Player('Tom', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(1),
                3: Empath.Ping(1),
            }),
            Player('Oscar', claim=Saint),
            Player('Fraser', claim=Undertaker, night_info={
                2: Undertaker.Ping(Adam, Drunk),
            }),
            Player('Anna', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Adam, Tom, demon=False),
                2: FortuneTeller.Ping(Tom, Fraser, demon=False),
                3: FortuneTeller.Ping(Sula, Anna, demon=False),
            }),
        ],
        day_events={
            1: Execution(Adam),
            2: Execution(Fraser),
            3: [
                Dies(player=Matthew, after_nominated_by=Oscar),
                Dies(player=Tom, after_nominated_by=Matthew),
                Dies(player=You, after_nominated_by=Tom),
            ],
        },
        night_deaths={},
        hidden_characters=[Riot, Poisoner, Baron, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Washerwoman, Baron, Riot, Recluse, Empath, Saint, Drunk, FortuneTeller),
        (Washerwoman, Baron, Riot, Recluse, Empath, Saint, Drunk, FortuneTeller),
    )
    solution_endchars = (
        (Washerwoman, Riot, Riot, Recluse, Empath, Saint, Drunk, FortuneTeller),
        (Washerwoman, Riot, Riot, Riot,    Empath, Saint, Drunk, FortuneTeller),
    )

    return PuzzleDef(puzzle, solutions, solution_endchars=solution_endchars)


def puzzle_NQT50():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1m6a7k1/weekly_puzzle_50_art_imitates_life_life_imitates/

    Dan, Fraser, Tom, Sula, Josh, Olivia = range(6)
    puzzle_a = Puzzle(
        players=[
            Player('Dan', claim=Knight, night_info={
                1: Knight.Ping(Sula, Josh)
            }),
            Player('Fraser', claim=Librarian, night_info={
                1: Librarian.Ping(Dan, Olivia, Drunk)
            }),
            Player('Tom', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(3)
            }),
            Player('Sula', claim=Investigator, night_info={
                1: Investigator.Ping(Dan, Fraser, Goblin)
            }),
            Player('Josh', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        Dan: Drunk,
                        Sula: Investigator,
                        Olivia: Goblin,
                    })
                },
                night_info={2: Juggler.Ping(3)}
            ),
            Player('Olivia', claim=Artist),
        ],
        hidden_characters=[Leviathan, Goblin, Drunk],
        player_zero_is_you=False,
        hidden_self=[],
    )

    Sarah, Anna, Matthew, Oscar, Adam, Steph = range(6)
    puzzle_b = Puzzle(
        players=[
            Player('Sarah', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        Anna: Leviathan,
                        Steph: Leviathan,
                        Oscar: Goblin,
                        Adam: Goblin,
                        Matthew: Clockmaker,
                    })
                },
                night_info={2: Juggler.Ping(3)}
            ),
            Player('Anna', claim=Artist),
            Player('Matthew', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(2)
            }),
            Player('Oscar', claim=Librarian, night_info={
                1: Librarian.Ping(Anna, Steph, Drunk)
            }),
            Player('Adam', claim=Knight, night_info={
                1: Knight.Ping(Matthew, Oscar)
            }),
            Player('Steph', claim=Investigator, night_info={
                1: Investigator.Ping(Anna, Oscar, Goblin)
            }),
        ],
        hidden_characters=[Leviathan, Goblin, Drunk],
        player_zero_is_you=False,
        hidden_self=[],
    )

    anna_ping = Artist.Ping(~IsCategory(Tom, Townsfolk))
    olivia_ping = Artist.Ping(
        IsCharacter(Sarah, Goblin)
        | IsCharacter(Anna, Goblin)
        | IsCharacter(Steph, Goblin)
    )

    def solve_override():
        # Define a solve_override to implement more complex custom solve logic.
        # For this puzzle, we must eval each game's Artist ping on the other
        # game, so long as the Artist claim is True. We can write both Artist
        # checks as one big compound Info statement.
        solutions_a = list(solve(puzzle_a))
        solutions_b = list(solve(puzzle_b))
        for A in solutions_a:
            for B in solutions_b:
                cross_artist_info = ((
                    olivia_ping(B, None) | ~IsCharacter(Olivia, Artist)(A, None)
                ) & (
                    anna_ping(A, None) | ~IsCharacter(Anna, Artist)(B, None)
                ))
                if cross_artist_info.not_false():
                    yield A
                    yield B

    puzzle = (puzzle_a, puzzle_b)
    solutions = (
        (Knight, Goblin, Leviathan, Investigator, Drunk, Artist),
        (Goblin, Artist, Clockmaker, Librarian, Leviathan, Drunk),
    )
    return PuzzleDef(puzzle, solutions, solve_override=solve_override())


def puzzle_NQT51():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1md9030/weekly_puzzle_51_weird_science/

    You, Oscar, Sarah, Fraser, Dan, Hannah, Tim, Josh = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Hannah, Tim, Artist),
            }),
            Player('Oscar', claim=Slayer),
            Player('Sarah', claim=Recluse),
            Player('Fraser', claim=Golem),
            Player('Dan', claim=Virgin),
            Player('Hannah', claim=Noble, night_info={
                1: Noble.Ping(Sarah, Tim, Josh),
            }),
            Player('Tim', claim=Artist,
                day_info={1: Artist.Ping(~IsCharacter(Hannah, Boffin))},
                night_info={1: NightWatchman.Ping(Josh)},
            ),
            Player('Josh', claim=NightWatchman, night_info={
                1: NightWatchman.Choice(Tim)
            }),
        ],
        day_events={
            1: [
                Slayer.Shot(player=Oscar, target=Sarah, died=True),
                Dies(player=Tim, after_nominated_by=Fraser),
                ExecutionByST(player=You, after_nominating=Dan),
            ],
        },
        night_deaths={2: Hannah},
        hidden_characters=[Kazali, Boffin, Poisoner, ScarletWoman, Spy],
        hidden_self=[],
    )
    solutions = (
        (Washerwoman, Slayer, Recluse, Golem, Virgin, Noble, Spy, Kazali),
    )
    return PuzzleDef(puzzle, solutions)

def _puzzle_NQT52():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1n94vcg/weekly_puzzle_52_two_votes_is_enough/

    You, Dan, Olivia, Sarah, Sula, Josh, Anna, Fraser, Steph = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Undertaker, night_info={
                2: Undertaker.Ping(Josh, Imp),
            }),
            Player('Dan', claim=Investigator, night_info={
                1: Investigator.Ping(Anna, Steph, Spy),
            }),
            Player('Olivia', claim=Butler),
            Player('Sarah', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(0),
                3: Empath.Ping(0),
                4: Empath.Ping(1),
            }),
            Player('Sula', claim=Librarian, night_info={
                1: Librarian.Ping(You, Steph, Drunk),
            }),
            Player('Josh', claim=Virgin),
            Player('Anna', claim=Recluse),
            Player('Fraser', claim=Saint),
            Player('Steph', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Dan, Investigator)
            }),
        ],
        day_events={
            1: [
                UneventfulNomination(player=Josh, nominator=Dan),
                Execution(Josh),
            ],
            2: Execution(Dan),
            3:Execution(Sula),
        },
        night_deaths={2: Steph, 3: You, 4: Anna},
        hidden_characters=[Imp, Baron, Poisoner, ScarletWoman, Spy, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Drunk, Investigator, Butler, Imp, Librarian, Baron, Recluse, Saint,
            Ravenkeeper),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT53():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1ndehkk/weekly_puzzle_53_lets_do_the_time_warp_again/

    You, Sarah, Josh, Olivia, Tim, Aoife, Fraser, Jasmine = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Artist, day_info={
                2: Artist.Ping(~IsCategory(Sarah, Demon))
            }),
            Player('Sarah', claim=Klutz),
            Player('Josh', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Fraser),
                2: SnakeCharmer.Choice(Sarah),
            }),
            Player('Olivia', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        Aoife: Dreamer,
                        Tim: Mutant,
                        Fraser: Mutant,
                        Sarah: Vortox,
                    })
                },
                night_info={2: Juggler.Ping(2)}
            ),
            Player('Tim', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(4)
            }),
            Player('Aoife', claim=Dreamer, night_info={
                1: Dreamer.Ping(Olivia, Mutant, Witch),
            }),
            Player('Fraser', claim=Oracle, night_info={
                2: Oracle.Ping(0),
                3: Oracle.Ping(1),
            }),
            Player('Jasmine', claim=Mathematician, night_info={
                1: Mathematician.Ping(2),
            }),
        ],
        day_events={
            1: Execution(Aoife),
            2: [
                Dies(player=Josh, after_nominating=True),
                Execution(Olivia),
            ],
        },
        night_deaths={2: Jasmine, 3: You},
        hidden_characters=[FangGu, Vigormortis, NoDashii, Vortox, Witch, Mutant],
        hidden_self=[],
    )
    solutions = ((
        Artist, Klutz, SnakeCharmer, Witch, Clockmaker, Dreamer, Mutant, FangGu
    ),)
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT54():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1nhoojc/weekly_puzzle_54_silence_in_the_library/

    You, Fraser, Oscar, Steph, Anna, Olivia, Matthew = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Librarian, night_info={
                1: Librarian.Ping(None)
            }),
            Player('Fraser', claim=Recluse),
            Player('Oscar', claim=Investigator, night_info={
                1: Investigator.Ping(Fraser, Olivia, ScarletWoman)
            }),
            Player('Steph', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Oscar, Anna, demon=False),
                2: FortuneTeller.Ping(Steph, Olivia, demon=False),
                3: FortuneTeller.Ping(Fraser, Steph, demon=False),
            }),
            Player('Anna', claim=Empath, night_info={
                1: Empath.Ping(0),
            }),
            Player('Olivia', claim=Chef, night_info={
                1: Chef.Ping(0)
            }),
            Player('Matthew', claim=Ravenkeeper, night_info={
                3: Ravenkeeper.Ping(Oscar, Investigator)
            }),
        ],
        day_events={1: Execution(Anna), 2: Execution(Olivia)},
        night_deaths={2: You, 3: Matthew},
        hidden_characters=[Imp, Poisoner, Spy, Baron, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Drunk, Recluse, Baron, FortuneTeller, Empath, Chef, Imp),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT55():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1nxahl5/weekly_puzzle_55_the_life_of_a_flowergirl/

    You, Matt, Fraser, Steph, Aoife, Anna, Sarah, Jasmine = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Flowergirl,
                day_info={1: Flowergirl.Voters([You, Fraser, Steph, Aoife, Jasmine])},
                night_info={2: Flowergirl.Ping(True)}
            ),
            Player('Matt', claim=Seamstress, night_info={
                2: Seamstress.Ping(Sarah, Jasmine, same=True),
            }),
            Player('Fraser', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(4)
            }),
            Player('Steph', claim=Klutz),
            Player('Aoife', claim=Artist, day_info={
                1: Artist.Ping(~IsCharacter(Aoife, Artist))
            }),
            Player('Anna', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: Flowergirl,
                        Fraser: FangGu,
                        Aoife: FangGu,
                        Sarah: Mathematician,
                        Jasmine: Oracle,
                    })
                },
                night_info={2: Juggler.Ping(5)}
            ),
            Player('Sarah', claim=Mathematician, night_info={
                1: Mathematician.Ping(0),
            }),
            Player('Jasmine', claim=Oracle, night_info={
                2: Oracle.Ping(1),
                3: Oracle.Ping(1),
            }),
        ],
        day_events={
            1: Execution(Sarah),
            2: [Dies(player=You, after_nominating=True), Execution(Matt)],
        },
        night_deaths={2: Aoife, 3: Fraser},
        hidden_characters=[FangGu, Vigormortis, NoDashii, Vortox, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Flowergirl, Seamstress, Clockmaker, Klutz, Artist, Vortox,
            Mathematician, Witch),
    )
    return PuzzleDef(puzzle, solutions)

# This is the description of puzzle 56, uncomment when Legion is implemented
# def puzzle_NQT56():
#     # https://www.reddit.com/user/Not_Quite_Vertical/comments/1o5eneb/weekly_puzzle_56_meanwhile_at_the_legion_of_doom/

#     You, Aoife, Hannah, Matthew, Tom, Fraser, Sula, Sarah = range(8)
#     puzzle = Puzzle(
#         players=[
#             Player('You', claim=Saint),
#             Player('Aoife', claim=Oracle, night_info={
#                 2: Oracle.Ping(1),
#                 3: Oracle.Ping(2),
#             }),
#             Player('Hannah', claim=Slayer, day_info={
#                 3: Slayer.Shot(Fraser, died=False),
#             }),
#             Player('Matthew', claim=Empath, night_info={
#                 1: Empath.Ping(2),
#             }),
#             Player('Tom', claim=Knight, night_info={
#                 1: Knight.Ping(Matthew, Aoife),
#             }),
#             Player('Fraser', claim=Investigator, night_info={
#                 1: Investigator.Ping(You, Hannah, Poisoner),
#             }),
#             Player('Sula', claim=Washerwoman, night_info={
#                 1: Washerwoman.Ping(You, Sarah, Chambermaid),
#             }),
#             Player('Sarah', claim=Chambermaid, night_info={
#                 1: Chambermaid.Ping(Aoife, Tom, 2),
#                 2: Chambermaid.Ping(Tom, Fraser, 1),
#             }),
#         ],
#         day_events={
#             1: Execution(Matthew),
#             2: Execution(Sarah),
#         },
#         night_deaths={
#             2: Sula,
#             3: Tom,
#         },
#         hidden_characters=[Legion, Imp, Poisoner],
#         hidden_self=[],
#     )
#     solutions = ((
#         Saint, Poisoner, Slayer, Empath, Knight, Imp, Washerwoman, Chambermaid
#     ),)
#     return PuzzleDef(puzzle, solutions)


def puzzle_NQT57():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1o7eafy/weekly_puzzle_57_neither_victims_nor_executioners

    You, Matt, Steph, Dan, Sarah, Fraser, Adam, Aoife = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Noble, night_info={
                1: Noble.Ping(Steph, Sarah, Aoife),
            }),
            Player('Matt', claim=TeaLady),
            Player('Steph', claim=Oracle, night_info={
                2: Oracle.Ping(1),
                3: Oracle.Ping(1),
                4: Oracle.Ping(1),
            }),
            Player('Dan', claim=Slayer, day_info={
                2: Slayer.Shot(Adam, died=False),
            }),
            Player('Sarah', claim=Seamstress, night_info={
                2: Seamstress.Ping(Adam, You, same=True),
            }),
            Player('Fraser', claim=Artist, day_info={
                4: Artist.Ping(~IsCategory(Matt, Demon)),
            }),
            Player('Adam', claim=Chef, night_info={
                1: Chef.Ping(0),
            }),
            Player('Aoife', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Fraser, Artist),
            }),
        ],
        day_events={
            1: Execution(You, died=False),
            2: Execution(Dan),
            3: Execution(You, died=False),
        },
        night_deaths={
            2: Aoife,
            3: Sarah,
            4: You,
        },
        hidden_characters=[Vigormortis, Poisoner, DevilsAdvocate],
        hidden_self=[],
    )
    solutions = (
        (Noble, TeaLady, Oracle, Slayer, Seamstress, Vigormortis,
          Chef, Poisoner),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT58():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1ocd6pd/weekly_puzzle_58_minus_one_thats_three/

    You, Fraser, Jasmine, Adam, Oscar, Sula, Matthew, Steph, Tom = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Dreamer, night_info={
                1: Dreamer.Ping(Oscar, NightWatchman, Xaan),
                2: Dreamer.Ping(Adam, Politician, Riot),
                3: Dreamer.Ping(Sula, Shugenja, Spy),
            }),
            Player('Fraser', claim=Politician),
            Player('Jasmine', claim=Puzzlemaster, day_info={
                2: Puzzlemaster.Ping(guess=Oscar, demon=You),
            }),
            Player('Adam', claim=Noble, night_info={
                1: Noble.Ping(You, Jasmine, Matthew)
            }),
            Player('Oscar', claim=NightWatchman, night_info={
                1: NightWatchman.Choice(Matthew)
            }),
            Player('Sula', claim=Shugenja, night_info={
                1: Shugenja.Ping(clockwise=False),
            }),
            Player('Matthew', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        Fraser: Riot,
                        Jasmine: Politician,
                        Adam: Noble,
                        Steph: NightWatchman,
                        Tom: Xaan,
                    })
                },
                night_info={2: Juggler.Ping(2)}
            ),
            Player('Steph', claim=NightWatchman, night_info={
                1: NightWatchman.Choice(Sula)
            }),
            Player('Tom', claim=Seamstress, night_info={
                3: Seamstress.Ping(Sula, Adam, same=False),
            }),
        ],
        day_events={
            1: Execution(Steph),
            2: Execution(Oscar),
            3: [
                Dies(player=Sula, after_nominated_by=Tom),
                Dies(player=Tom, after_nominated_by=Sula),
                Dies(player=Jasmine, after_nominated_by=Tom),
                Dies(player=You, after_nominated_by=Jasmine),
            ],
        },
        night_deaths={},
        hidden_characters=[Riot, Spy, Xaan, Politician],
        hidden_self=[],
    )
    solutions = (
        (Dreamer, Politician, Puzzlemaster, Riot, Xaan, Shugenja, Juggler,
            NightWatchman, Seamstress),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT59():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1ohgy3j/weekly_puzzle_59_fiftyfifty/

    You, Steph, Olivia, Oscar, Josh, Fraser, Jasmine, Matthew, Adam = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Matthew, Chef),
            }),
            Player('Steph', claim=Saint),
            Player('Olivia', claim=Investigator, night_info={
                1: Investigator.Ping(Jasmine, Adam, Spy)
            }),
            Player('Oscar', claim=Butler),
            Player('Josh', claim=Recluse),
            Player('Fraser', claim=Virgin),
            Player('Jasmine', claim=Empath, night_info={
                1: Empath.Ping(1),
                2: Empath.Ping(2),
                3: Empath.Ping(1),
            }),
            Player('Matthew', claim=Chef, night_info={
                1: Chef.Ping(0)
            }),
            Player('Adam', claim=Undertaker, night_info={
                2: Undertaker.Ping(Jasmine, Empath),
                3: Undertaker.Ping(Olivia, Investigator),
                4: Undertaker.Ping(Matthew, Chef),
            }),
        ],
        day_events={
            1: ExecutionByST(player=Jasmine, after_nominating=Fraser),
            2: Execution(Olivia),
            3: Execution(Matthew),
        },
        night_deaths={2: You, 3: Steph, 4: Josh},
        hidden_characters=[Imp, Poisoner, Spy, Baron, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Ravenkeeper, Saint, Investigator, Imp, Recluse, Virgin, Spy, Chef,
            Undertaker),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT60():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1othutr/weekly_puzzle_60_whats_a_mind_goblin/

    You, Olivia, Tim, Fraser, Jasmine, Matthew, Aoife, Sarah = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Goblin, night_info={
                1: PoppyGrower.InPlay(),
            }),
            Player('Olivia', claim=PoppyGrower),
            Player('Tim', claim=Librarian, night_info={
                1: Librarian.Ping(You, Aoife, Drunk)
            }),
            Player('Fraser', claim=Artist, day_info={
                3: Artist.Ping(~IsCategory(Olivia, Townsfolk))
            }),
            Player('Jasmine', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Tim, Fraser, Artist)
            }),
            Player('Matthew', claim=Empath, night_info={
                1: Empath.Ping(2),
                2: Empath.Ping(2),
                3: Empath.Ping(2),
            }),
            Player('Aoife', claim=Sage, night_info={
                2: Sage.Ping(Olivia, Fraser),
            }),
            Player('Sarah', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Fraser, Olivia, demon=False)
            }),
        ],
        day_events={
            1: Execution(Sarah),
            2: Execution(Tim),
        },
        night_deaths={2: Aoife, 3: You},
        hidden_characters=[NoDashii, Vortox, Goblin, Drunk],
        hidden_self=[Goblin],
    )
    solutions = (
        (Goblin, PoppyGrower, Librarian, Artist, NoDashii, Empath, Drunk,
            FortuneTeller),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT61():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1p42jqa/weekly_puzzle_61_thus_with_a_kiss_i_die/

    You, Matthew, Fraser, Steph, Josh, Anna, Tim, Oscar = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Savant, day_info={
                1: Savant.Ping(
                    LongestRowOfTownsfolk(3),
                    IsInPlay(NoDashii) & IsInPlay(Witch) & Clockmaker.Ping(3),
                ),
                2: Savant.Ping(
                    ExactlyN(N=2, args=[
                        IsCategory(Steph, Townsfolk),
                        IsCategory(Josh, Townsfolk),
                        IsCategory(Oscar, Townsfolk),
                    ]),
                    CharacterTypesAmongPlayers([Matthew, Steph, Josh, Tim], 2)
                ),
            }),
            Player('Matthew', claim=Seamstress, night_info={
                1: Seamstress.Ping(Fraser, Anna, same=True),
            }),
            Player('Fraser', claim=Mathematician, night_info={
                1: Mathematician.Ping(2),
                2: Mathematician.Ping(2),
                3: Mathematician.Ping(2),
            }),
            Player('Steph', claim=Sweetheart),
            Player('Josh', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: Savant,
                        Matthew: Vigormortis,
                        Fraser: Mathematician,
                        Steph: Witch,
                        Tim: FangGu,
                    })
                },
                night_info={2: Juggler.Ping(0)}
            ),
            Player('Anna', claim=Oracle, night_info={
                2: Oracle.Ping(0),
                3: Oracle.Ping(0),
            }),
            Player('Tim', claim=Dreamer, night_info={
                1: Dreamer.Ping(Fraser, Mathematician, Witch),
                2: Dreamer.Ping(Josh, Mutant, FangGu),
            }),
            Player('Oscar', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Fraser),
            }),
        ],
        day_events={
            1: [
                Dies(player=Oscar, after_nominating=True),
                Execution(Matthew),
            ],
            2: Execution(You),
        },
        night_deaths={2: Steph, 3: Tim},
        hidden_characters=[FangGu, Vigormortis, NoDashii, Vortox, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Savant, Seamstress, Witch, Sweetheart, Juggler, NoDashii, Dreamer,
            SnakeCharmer),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT63():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1q79oja/weekly_puzzle_63_the_limiting_factor/

    You, Matt, Fraser, Steph, Tom, Anna, Olivia, Josh, Dan = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Matt, Josh, Empath)
            }),
            Player('Matt', claim=Butler),
            Player('Fraser', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Matt, Steph, demon=False),
            }),
            Player('Steph', claim=Undertaker, night_info={
                2: Undertaker.Ping(Fraser, Poisoner),
                3: Undertaker.Ping(You, Washerwoman),
                4: Undertaker.Ping(Olivia, Investigator),
            }),
            Player('Tom', claim=Recluse),
            Player('Anna', claim=Saint),
            Player('Olivia', claim=Investigator, night_info={
                1: Investigator.Ping(Steph, Josh, Baron),
            }),
            Player('Josh', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(0),
                3: Empath.Ping(0),
                3: Empath.Ping(2),
            }),
            Player('Dan', claim=Ravenkeeper, night_info={
                4: Ravenkeeper.Ping(Steph, Undertaker)
            }),
        ],
        day_events={
            1: Execution(Fraser),
            2: Execution(You),
            3: Execution(Olivia),
        },
        night_deaths={2: Matt, 3: Anna, 4: Dan},
        hidden_characters=[Imp, ScarletWoman, Spy, Baron, Poisoner, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Washerwoman, Butler, FortuneTeller, Poisoner, Imp, Saint, Investigator,
            Empath, Ravenkeeper),
    )
    return PuzzleDef(puzzle, solutions)


# Where did this puzzle come from?
# def puzzle_NQT64():
#     # https://www.reddit.com/r/BloodOnTheClocktower/comments/1qejlkp/weekly_puzzle_64_featuring_the_pope/

#     You, Olivia, Fraser, Tim, Sarah, Hannah, Aoife, Josh = range(8)
#     puzzle = Puzzle(
#         players=[
#             Player('You', claim=Seamstress, night_info={
#                 1: Seamstress.Ping(Sarah, Aoife, same=True),
#             }),
#             Player('Olivia', claim=Sage, night_info={
#                 3: Sage.Ping(Tim, Josh),
#             }),
#             Player('Fraser', claim=SnakeCharmer, night_info={
#                 1: SnakeCharmer.Choice(Josh),
#                 2: SnakeCharmer.Choice(Hannah),
#             }),
#             Player('Tim', claim=Artist, day_info={
#                 3: Artist.Ping(IsCategory(Aoife, Demon))
#             }),
#             Player('Sarah', claim=Mathematician, night_info={
#                 1: Mathematician.Ping(0),
#             }),
#             Player('Hannah', claim=Juggler,
#                 day_info={
#                     1: Juggler.Juggle({
#                         You: Vortox,
#                         Olivia: Vortox,
#                         Tim: NoDashii,
#                         Sarah: NoDashii,
#                         Aoife: Vigormortis,
#                     })
#                 },
#                 night_info={2: Juggler.Ping(0)}
#             ),
#             Player('Aoife', claim=Clockmaker, night_info={
#                 1: Clockmaker.Ping(4)
#             }),
#             Player('Josh', claim=Oracle, night_info={
#                 2: Oracle.Ping(1),
#                 3: Oracle.Ping(1),
#             }),
#         ],
#         day_events={
#             1: Execution(You),
#             2: [
#                 Dies(player=Hannah, after_nominating=True),
#                 Execution(Fraser),
#             ],
#         },
#         night_deaths={2: Sarah, 3: Olivia},
#         hidden_characters=[Vigormortis, NoDashii, Vortox, Witch, Mutant],
#         hidden_self=[],
#     )
#     solutions = (
#         (Seamstress, Sage, SnakeCharmer, Vigormortis, Mathematician, Juggler,
#             Clockmaker, Witch),
#     )
#     return PuzzleDef(puzzle, solutions)

def puzzle_NQT65():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1qqaf8t/weekly_puzzle_65_the_slipup/

    You, Tom, Anna, Sarah, Fraser, Oscar, Dan, Matt = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Klutz),
            Player('Tom', claim=Seamstress, night_info={
                2: Seamstress.Ping(Anna, Dan, same=False),
            }),
            Player('Anna', claim=Mathematician, night_info={
                1: Mathematician.Ping(0),
                2: Mathematician.Ping(0),
            }),
            Player('Sarah', claim=Artist, day_info={
                1: Artist.Ping(IsCategory(Tom, Demon) | IsCategory(Matt, Demon))
            }),
            Player('Fraser', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Matt),
                2: SnakeCharmer.Choice(Oscar),
                3: SnakeCharmer.Choice(Tom),
            }),
            Player('Oscar', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        Tom: Seamstress,
                        Fraser: SnakeCharmer,
                        Matt: Oracle,
                    })
                },
                night_info={2: Juggler.Ping(1)}
            ),
            Player('Dan', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(4)
            }),
            Player('Matt', claim=Oracle, night_info={
                2: Oracle.Ping(0),
                3: Oracle.Ping(1),
            }),

        ],
        day_events={
            1: [
                Execution(You),
                Klutz.Choice(player=You, choice=Dan),
            ],
            2: [
                Dies(player=Anna, after_nominating=True),
                Execution(Oscar),
            ],
        },
        night_deaths={2: Sarah, 3: Tom},
        hidden_characters=[FangGu, NoDashii, Vortox, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Klutz, FangGu, Mathematician, Artist, Witch, Juggler, Mutant, Oracle),
    )
    solution_endchars = (
        (Klutz, FangGu, Mathematician, Artist, Witch, Juggler, FangGu, Oracle),
    )
    return PuzzleDef(puzzle, solutions, solution_endchars=solution_endchars)

def puzzle_NQT66():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1qvsfho/weekly_puzzle_66_the_useful_idiot/

    You, Aoife, Matt, Fraser, Olivia, Tim, Sarah  = range(7)
    puzzle = Puzzle(
        players=[
            Player('You', claim=VillageIdiot, night_info={
                1: VillageIdiot.Ping(Tim, is_evil=True),
                2: VillageIdiot.Ping(Olivia, is_evil=False),
            }),
            Player('Aoife', claim=VillageIdiot, night_info={
                1: VillageIdiot.Ping(Matt, is_evil=True),
                2: VillageIdiot.Ping(Olivia, is_evil=True),
                3: VillageIdiot.Ping(You, is_evil=False),
            }),
            Player('Matt', claim=VillageIdiot, night_info={
                2: VillageIdiot.Ping(Olivia, is_evil=True),
                1: VillageIdiot.Ping(Aoife, is_evil=False),
                3: VillageIdiot.Ping(Fraser, is_evil=True),
            }),
            Player('Fraser', claim=Investigator, night_info={
                1: Investigator.Ping(Matt, Tim, Poisoner)
            }),
            Player('Olivia', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        Aoife: Imp,
                        Matt: Imp,
                        Sarah: Imp,
                    })
                },
                night_info={2: Juggler.Ping(0)}
            ),
            Player('Tim', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Matt, VillageIdiot)
            }),
            Player('Sarah', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Matt, Tim, demon=False),
                2: FortuneTeller.Ping(Olivia, Sarah, demon=False),
                3: FortuneTeller.Ping(Aoife, Sarah, demon=True),
            }), 
        ],
        day_events={
            1: Execution(Fraser),
            2: Execution(You),
        },
        night_deaths={2: Tim, 3: Olivia},
        hidden_characters=[Imp, Poisoner],
        hidden_self=[],
        allow_duplicate_tokens_in_bag=True,
    )
    solutions = (
        (VillageIdiot, VillageIdiot, Poisoner, Investigator, Juggler, Imp, 
            FortuneTeller),
    )
    solution_endchars = (
        (VillageIdiot, VillageIdiot, Imp, Investigator, Juggler, Imp, 
            FortuneTeller),
    )
    return PuzzleDef(puzzle, solutions, solution_endchars=solution_endchars)


def puzzle_NQT67():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1ratkwi/weekly_puzzle_67_minus_one_thats_three_times_two/

    You, Adam, Sarah, Oscar, Fraser, Hannah, Matthew, Tim, Jasmine = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Juggler, night_info={
                2: Juggler.Ping(2),
            }, day_info={
                1: Juggler.Juggle({Sarah: Politician, Oscar: Politician, Fraser: Xaan, Tim: Puzzlemaster}),
            }),
            Player('Adam', claim=Seamstress, night_info={
                1: Seamstress.Ping(Tim, Sarah, same=True),
            }),
            Player('Sarah', claim=Noble, night_info={
                1: Noble.Ping(Adam, You, Jasmine),
            }),
            Player('Oscar', claim=Shugenja, night_info={
                1: Shugenja.Ping(clockwise=False),
            }),
            Player('Fraser', claim=Seamstress, night_info={
                1: Seamstress.Ping(You, Hannah, same=True),
            }),
            Player('Hannah', claim=Politician),
            Player('Matthew', claim=NightWatchman, night_info={
                3: NightWatchman.Choice(Oscar),
            }),
            Player('Tim', claim=Puzzlemaster, day_info={
                2: Puzzlemaster.Ping(guess=Sarah, demon=Matthew),
            }),
            Player('Jasmine', claim=Dreamer, night_info={
                1: Dreamer.Ping(You, Juggler, Xaan),
                2: Dreamer.Ping(Oscar, Shugenja, Spy),
                3: Dreamer.Ping(Hannah, Politician, Xaan),
            }),
        ],
        day_events={
            1: Execution(Adam),
            2: Execution(Tim),
            3: [
                Dies(player=Fraser, after_nominating=False, after_nominated_by=Oscar),
                Dies(player=Oscar, after_nominating=False, after_nominated_by=Fraser),
                Dies(player=Jasmine, after_nominating=False, after_nominated_by=Oscar),
                Dies(player=You, after_nominating=False, after_nominated_by=Jasmine),
            ],
        },
        hidden_characters=[Riot, Spy, Xaan, Politician],
        hidden_self=[],
    )
    solutions = (
        (Juggler, Seamstress, Spy, Shugenja, Riot, Politician, NightWatchman,
            Puzzlemaster, Dreamer),
    )
    solution_endchars = (
        (Juggler, Seamstress, Riot, Shugenja, Riot, Politician, NightWatchman,
            Puzzlemaster, Dreamer),
    )
    return PuzzleDef(puzzle, solutions, solution_endchars=solution_endchars)


def puzzle_NQT68():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1redslq/weekly_puzzle_68_the_numbers_are_all_wrong/

    You, Tom, Jasmine, Fraser, Sarah, Matthew, Anna, Olivia = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Mathematician, night_info={
                1: Mathematician.Ping(1),
                2: Mathematician.Ping(2),
            }),
            Player('Tom', claim=Juggler, night_info={
                2: Juggler.Ping(3),
            }, day_info={
                1: Juggler.Juggle({Sarah: Witch, Matthew: Mutant, Anna: SnakeCharmer, Olivia: Mutant}),
            }),
            Player('Jasmine', claim=Dreamer, night_info={
                1: Dreamer.Ping(Sarah, Oracle, Witch),
            }),
            Player('Fraser', claim=Seamstress, night_info={
                1: Seamstress.Ping(You, Tom, same=False),
            }),
            Player('Sarah', claim=Oracle, night_info={
                2: Oracle.Ping(0),
                3: Oracle.Ping(0),
            }),
            Player('Matthew', claim=Artist, day_info={
                3: Artist.Ping(IsCategory(Tom, Townsfolk)),
            }),
            Player('Anna', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Tom),
                2: SnakeCharmer.Choice(Matthew),
                3: SnakeCharmer.Choice(Sarah),
            }),
            Player('Olivia', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(1),
            }),
        ],
        day_events={
            1: [
                Dies(player=Fraser, after_nominating=True),
                Execution(Olivia),
            ],
            2: Execution(Tom),
        },
        night_deaths={
            2: Jasmine,
            3: You,
        },
        hidden_characters=[Vortox, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Mathematician, Juggler, Dreamer, Seamstress, Vortox, Mutant, Witch,
            Clockmaker),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT69_alt():
    # Initial proposed puzzle, has multiple solutions due to unforseen timing
    # issues your Sweetheart poisoning kicking in just before the Klutz is
    # executed.
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1rlklze/weekly_puzzle_69_thats_the_sects_number/

    You, Dan, Hannah, Jasmine, Matt, Sarah, Fraser, Oscar, Tim = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Sweetheart),
            Player('Dan', claim=Oracle, night_info={
                2: Oracle.Ping(1),
            }),
            Player('Hannah', claim=Artist, day_info={
                2: Artist.Ping(~IsCategory(Dan, Townsfolk)),
            }),
            Player('Jasmine', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Hannah),
                2: SnakeCharmer.Choice(Sarah),
                3: SnakeCharmer.Choice(Fraser),
            }),
            Player('Matt', claim=Klutz),
            Player('Sarah', claim=Seamstress, night_info={
                2: Seamstress.Ping(Hannah, Tim, same=True),
            }),
            Player('Fraser', claim=Mathematician, night_info={
                1: Mathematician.Ping(1),
                2: Mathematician.Ping(1),
            }),
            Player('Oscar', claim=Sage, night_info={
                2: Sage.Ping(Sarah, Tim),
            }),
            Player('Tim', claim=Juggler, night_info={
                2: Juggler.Ping(0),
            }, day_info={
                1: Juggler.Juggle({You: Sweetheart, Jasmine: NoDashii, Matt: Klutz, Sarah: FangGu, Oscar: Sage}),
            }),
        ],
        day_events={
            1: [
                Dies(player=You, after_nominating=True),
                Execution(Matt),
                Klutz.Choice(player=Matt, choice=Jasmine),
            ],
            2: [
                Dies(player=Dan, after_nominating=True),
                Execution(Hannah),
            ],
        },
        night_deaths={
            2: Oscar,
            3: Fraser,
        },
        hidden_characters=[FangGu, Vigormortis, NoDashii, Vortox, Witch, Mutant],
        hidden_self=[],
    )

    solutions = (
        (Sweetheart, Witch, Artist, SnakeCharmer, Klutz, NoDashii,
            Mathematician, Sage, Juggler),
        (Sweetheart, Oracle, Witch, Vortox, Klutz, Seamstress, Mathematician,
            Sage, Juggler),
        (Sweetheart, Oracle, Artist, Vortox, Klutz, Witch, Mathematician, Sage,
            Juggler),
        (Sweetheart, Oracle, Artist, Vortox, Klutz, Seamstress,
            Mathematician, Sage, Witch),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT69():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1rlklze/weekly_puzzle_69_thats_the_sects_number/

    You, Hannah, Matt, Adam, Fraser, Sarah, Tom, Oscar, Dan = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Sage, night_info={
                3: Sage.Ping(Adam, Tom),
            }),
            Player('Hannah', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Sarah),
                2: SnakeCharmer.Choice(Dan),
            }),
            Player('Matt', claim=Sweetheart),
            Player('Adam', claim=Oracle, night_info={
                2: Oracle.Ping(1),
                3: Oracle.Ping(1),
            }),
            Player('Fraser', claim=Artist, day_info={
                3: Artist.Ping(~IsCharacter(Fraser, Artist)),
            }),
            Player('Sarah', claim=Juggler, night_info={
                2: Juggler.Ping(1),
            }, day_info={
                1: Juggler.Juggle({You: Witch, Hannah: NoDashii, Matt: Mutant, Fraser: NoDashii}),
            }),
            Player('Tom', claim=Mathematician, night_info={
                1: Mathematician.Ping(2),
                2: Mathematician.Ping(1),
                3: Mathematician.Ping(2),
            }),
            Player('Oscar', claim=Seamstress, night_info={
                1: Seamstress.Ping(Hannah, Adam, same=True),
            }),
            Player('Dan', claim=Klutz, day_info={
                2: Klutz.Choice(player=Dan, choice=Tom),
            }),
        ],
        day_events={
            1: [
                Dies(player=Oscar, after_nominating=True),
                Execution(Matt),
            ],
            2: [
                Dies(player=Sarah, after_nominating=True),
                Execution(Hannah),
            ],
        },
        night_deaths={
            2: Dan,
            3: You,
        },
        hidden_characters=[FangGu, Vigormortis, NoDashii, Vortox, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Sage, SnakeCharmer, Sweetheart, Oracle, NoDashii, Witch, Mathematician,
            Seamstress, Klutz),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT70():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1rrvgzh/weekly_puzzle_70_digging_your_own_grave/

    You, Dan, Hannah, Tom, Sarah, Matthew, Fraser, Adam, Jasmin = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(0),
            }),
            Player('Dan', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Sarah, Fraser, demon=False),
                2: FortuneTeller.Ping(You, Hannah, demon=False),
                3: FortuneTeller.Ping(Dan, Hannah, demon=False),
            }),
            Player('Hannah', claim=Librarian, night_info={
                1: Librarian.Ping(Tom, Fraser, Drunk),
            }),
            Player('Tom', claim=Undertaker, night_info={
                2: Undertaker.Ping(Sarah, Butler),
                3: Undertaker.Ping(You, Baron),
                4: Undertaker.Ping(Dan, Spy),
            }),
            Player('Sarah', claim=Butler),
            Player('Matthew', claim=Saint),
            Player('Fraser', claim=Investigator, night_info={
                1: Investigator.Ping(Hannah, Sarah, Spy),
            }),
            Player('Adam', claim=Recluse),
            Player('Jasmin', claim=Ravenkeeper, night_info={
                4: Ravenkeeper.Ping(Tom, Undertaker),
            }),
        ],
        day_events={
            1: Execution(Sarah),
            2: Execution(You),
            3: Execution(Dan),
        },
        night_deaths={
            2: Adam,
            3: Fraser,
            4: Jasmin,
        },
        hidden_characters=[Imp, Poisoner, Spy, Baron, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Empath, FortuneTeller, Poisoner, Undertaker, Butler, Imp, Investigator,
            Recluse, Ravenkeeper),
    )
    return PuzzleDef(puzzle, solutions)

# def puzzle_NQT71_alt1():
#     # https://discord.com/channels/569683781800296501/854891541969109033/1483902503547572335
#     # Broken version of puzzle 71 due to NQT bug. clockchecker also doesn't find
#     # all solutions. TODO: figure out why and fix.
#     You, Sarah, Matthew, Hannah, Tom, Oscar, Aoife, Fraser = range(8)
#     puzzle = Puzzle(
#         players=[
#             Player('You', claim=Mathematician, night_info={
#                 1: Mathematician.Ping(0),
#                 2: Mathematician.Ping(1),
#             }),
#             Player('Sarah', claim=VillageIdiot, night_info={
#                 1: VillageIdiot.Ping(Aoife, is_evil=True),
#                 2: VillageIdiot.Ping(Fraser, is_evil=True),
#                 3: VillageIdiot.Ping(Matthew, is_evil=True),
#             }),
#             Player('Matthew', claim=Slayer, day_info={
#                 3: Slayer.Shot(Oscar, died=False),
#             }),
#             Player('Hannah', claim=Ravenkeeper, night_info={
#                 2: Ravenkeeper.Ping(Oscar, Vortox),
#             }),
#             Player('Tom', claim=Mutant),
#             Player('Oscar', claim=FortuneTeller, night_info={
#                 1: FortuneTeller.Ping(Aoife, You, demon=True),
#                 2: FortuneTeller.Ping(Matthew, Tom, demon=False),
#                 3: FortuneTeller.Ping(Oscar, Fraser, demon=False),
#             }),
#             Player('Aoife', claim=Noble, night_info={
#                 1: Noble.Ping(Matthew, Fraser, Hannah),
#             }),
#             Player('Fraser', claim=Chef, night_info={
#                 1: Chef.Ping(0),
#             }),
#         ],
#         day_events={
#             1: Execution(You),
#             2: Execution(Aoife),
#         },
#         night_deaths={
#             2: Hannah,
#             3: Tom,
#         },
#         hidden_characters=[NoDashii, Vortox, ScarletWoman, Mutant],
#         hidden_self=[],
#     )
#     solutions = (
#         # TODO
#     )
#     return PuzzleDef(puzzle, solutions)

def puzzle_NQT71_alt2():
    # https://discord.com/channels/569683781800296501/854891541969109033/1484584714785390713
    # Broken version of puzzle 71 due to NQT bug
    You, Sarah, Aoife, Tom, Fraser, Josh, Hannah, Dan = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Josh),
            }),
            Player('Sarah', claim=Empath, night_info={
                1: Empath.Ping(1),
                2: Empath.Ping(1),
                3: Empath.Ping(0),
            }),
            Player('Aoife', claim=VillageIdiot, night_info={
                1: VillageIdiot.Ping(Tom, is_evil=False),
                2: VillageIdiot.Ping(Fraser, is_evil=False),
                3: VillageIdiot.Ping(Josh, is_evil=True),
            }),
            Player('Tom', claim=Slayer, day_info={
                3: Slayer.Shot(Sarah, died=False),
            }),
            Player('Fraser', claim=Ravenkeeper, night_info={
                3: Ravenkeeper.Ping(Josh, Chef),
            }),
            Player('Josh', claim=Chef, night_info={
                1: Chef.Ping(1),
            }),
            Player('Hannah', claim=Mutant),
            Player('Dan', claim=Mathematician, night_info={
                1: Mathematician.Ping(1),
                2: Mathematician.Ping(0),
            }),
        ],
        day_events={
            1: Execution(You),
            2: Execution(Dan),
        },
        night_deaths={
            2: Hannah,
            3: Fraser,
        },
        hidden_characters=[NoDashii, Vortox, ScarletWoman, Mutant],
        hidden_self=[],
    )
    solutions = (
        (SnakeCharmer, Empath, ScarletWoman, Slayer, NoDashii, Chef, Mutant,
            Mathematician),
        (SnakeCharmer, ScarletWoman, Mutant, Slayer, Ravenkeeper, Chef,
            NoDashii, Mathematician),
        (SnakeCharmer, ScarletWoman, VillageIdiot, Mutant, Ravenkeeper, Chef,
            NoDashii, Mathematician),
        (SnakeCharmer, Mutant, ScarletWoman, Slayer, Ravenkeeper, Chef,
            NoDashii, Mathematician),
        (SnakeCharmer, Empath, ScarletWoman, Mutant, Ravenkeeper, Chef,
            NoDashii, Mathematician),
        (SnakeCharmer, Mutant, VillageIdiot, Slayer, Ravenkeeper, ScarletWoman,
            NoDashii, Mathematician),
    )
    return PuzzleDef(puzzle, solutions)

def _puzzle_NQT71():
    # TODO: Currently not solving correctly!
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1s2alxt/weekly_puzzle_71_the_disappearing_act/

    You, Tom, Oscar, Fraser, Hannah, Sarah, Dan, Matt = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Dan),
                2: SnakeCharmer.Choice(Sarah),
                3: SnakeCharmer.Choice(Matt),
            }),
            Player('Tom', claim=Juggler, night_info={
                2: Juggler.Ping(1),
            }, day_info={
                1: Juggler.Juggle({Oscar: Mutant, Fraser: Ravenkeeper, Dan: NoDashii}),
            }),
            Player('Oscar', claim=Mutant),
            Player('Fraser', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Matt, Mutant),
            }),
            Player('Hannah', claim=Empath, night_info={
                1: Empath.Ping(0),
            }),
            Player('Sarah', claim=Mathematician, night_info={
                1: Mathematician.Ping(1),
                2: Mathematician.Ping(0),
                3: Mathematician.Ping(0),
            }),
            Player('Dan', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(4),
            }),
            Player('Matt', claim=VillageIdiot, night_info={
                1: VillageIdiot.Ping(Fraser, is_evil=True),
                2: VillageIdiot.Ping(Oscar, is_evil=True),
                3: VillageIdiot.Ping(Tom, is_evil=True),
            }),
        ],
        day_events={
            1: Execution(Hannah),
            2: Execution(Oscar),
        },
        night_deaths={
            2: Fraser,
            3: Tom,
        },
        hidden_characters=[NoDashii, Vortox, ScarletWoman, Mutant],
        hidden_self=[],
    )
    solutions = (
        (SnakeCharmer, Juggler, Mutant, NoDashii, Empath, Mathematician,
            ScarletWoman, VillageIdiot),
    )
    return PuzzleDef(puzzle, solutions)

# TODO: NQT72, has Legion

def puzzle_NQT73():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1ssip2i/weekly_puzzle_73_opening_theory/

    You, Jasmine, Fraser, Matthew, Sarah, Tom, Hannah, Olivia = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Butler),
            Player('Jasmine', claim=Artist, day_info={
                3: Artist.Ping(IsInPlay(ScarletWoman)),
            }),
            Player('Fraser', claim=Knight, night_info={
                1: Knight.Ping(You, Matthew),
            }),
            Player('Matthew', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Olivia),
                2: SnakeCharmer.Choice(Sarah),
                3: SnakeCharmer.Choice(Jasmine),
            }),
            Player('Sarah', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(4),
            }),
            Player('Tom', claim=Dreamer, night_info={
                1: Dreamer.Ping(Fraser, Knight, Poisoner),
            }),
            Player('Hannah', claim=Empath, night_info={
                1: Empath.Ping(1),
                2: Empath.Ping(1),
            }),
            Player('Olivia', claim=Chambermaid, night_info={
                1: Chambermaid.Ping(You, Fraser, 1),
                2: Chambermaid.Ping(Fraser, Matthew, 1),
            }),
        ],
        day_events={
            1: Execution(Tom),
            2: Execution(Olivia),
        },
        night_deaths={
            2: You,
            3: Hannah,
        },
        hidden_characters=[Imp, Vortox, Poisoner, ScarletWoman],
        hidden_self=[],
    )
    solutions = (
        (Butler, Artist, Knight, SnakeCharmer, Vortox, Dreamer, Empath,
            Poisoner),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT74():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1t6bg84/weekly_puzzle_74_youre_obviously_evil/

    You, Fraser, Aoife, Dan, Sarah, Oscar, Tom, Matt, Hannah = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Investigator, night_info={
                1: Investigator.Ping(Dan, Aoife, Spy),
            }),
            Player('Fraser', claim=Butler),
            Player('Aoife', claim=Empath, night_info={
                1: Empath.Ping(0),
            }),
            Player('Dan', claim=Ravenkeeper, night_info={
                4: Ravenkeeper.Ping(Oscar, Spy),
            }),
            Player('Sarah', claim=Undertaker, night_info={
                2: Undertaker.Ping(Fraser, Drunk),
                3: Undertaker.Ping(Tom, FortuneTeller),
            }),
            Player('Oscar', claim=Chef, night_info={
                1: Chef.Ping(0),
            }),
            Player('Tom', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Fraser, Aoife, demon=True),
                2: FortuneTeller.Ping(Tom, Matt, demon=False),
            }),
            Player('Matt', claim=Recluse),
            Player('Hannah', claim=Saint),
        ],
        day_events={
            1: Execution(Fraser),
            2: Execution(Tom),
            3: Execution(Sarah),
        },
        night_deaths={
            2: Aoife,
            3: Hannah,
            4: Dan,
        },
        hidden_characters=[Imp, Poisoner, ScarletWoman, Spy, Baron, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Investigator, Butler, Empath, Ravenkeeper, Undertaker, Imp,
            FortuneTeller, Poisoner, Saint),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT75():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1tdqrm8/weekly_puzzle_75_cut_from_the_same_cloth/

    You, Fraser, Hannah, Jasmine, Sarah, Matt, Adam, Tom = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Seamstress, night_info={
                1: Seamstress.Ping(Sarah, Adam, same=True),
            }),
            Player('Fraser', claim=Mathematician, night_info={
                1: Mathematician.Ping(2),
                2: Mathematician.Ping(0),
            }),
            Player('Hannah', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Matt),
                2: SnakeCharmer.Choice(Tom),
                3: SnakeCharmer.Choice(Fraser),
            }),
            Player('Jasmine', claim=Klutz, day_info={
            }),
            Player('Sarah', claim=Dreamer, night_info={
                1: Dreamer.Ping(Adam, Artist, Vigormortis),
                2: Dreamer.Ping(You, Seamstress, Vigormortis),
                3: Dreamer.Ping(Tom, Juggler, NoDashii),
            }),
            Player('Matt', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(2),
            }),
            Player('Adam', claim=Artist, day_info={
                1: Artist.Ping(IsCategory(Fraser, Demon)),
            }),
            Player('Tom', claim=Juggler, night_info={
                2: Juggler.Ping(0),
            }, day_info={
                1: Juggler.Juggle({You: NoDashii, Matt: Vigormortis}),
            }),
        ],
        day_events={
            1: [
                Execution(Jasmine),
                Klutz.Choice(player=Jasmine, choice=Matt),
            ],
            2: [
                Dies(player=Tom, after_nominating=True),
                Execution(You),
            ],
        },
        night_deaths={
            2: Adam,
            3: Fraser,
        },
        hidden_characters=[FangGu, Vigormortis, NoDashii, Vortox, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Seamstress, FangGu, Witch, Klutz, Dreamer, Mutant, Artist, Juggler),
    )
    solutions_endchars = (
        (Seamstress, FangGu, Witch, Klutz, Dreamer, FangGu, Artist, Juggler),
    )
    return PuzzleDef(puzzle, solutions, solutions_endchars)

# Puzzle 76 is an alternative puzzle format about narrowing down 3-for-3

def puzzle_NQT77():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1tpaat3/weekly_puzzle_77_yes_but_dont/

    You, Hannah, Matt, Fraser, Tom, Adam, Dan, Sarah, Josh = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Sarah, Baron),
            }),
            Player('Hannah', claim=Librarian, night_info={
                1: Librarian.Ping(Tom, Fraser, Drunk),
            }),
            Player('Matt', claim=Recluse, night_info={
                4: CharacterChange(Imp),
            }),
            Player('Fraser', claim=Undertaker, night_info={
                2: Undertaker.Ping(Adam, Drunk),
                3: Undertaker.Ping(Tom, Spy),
            }),
            Player('Tom', claim=Chef, night_info={
                1: Chef.Ping(0),
            }),
            Player('Adam', claim=Investigator, night_info={
                1: Investigator.Ping(Matt, Josh, Poisoner),
            }),
            Player('Dan', claim=Butler),
            Player('Sarah', claim=Saint),
            Player('Josh', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(1),
            }),
        ],
        day_events={
            1: Execution(Adam),
            2: Execution(Tom),
            3: Execution(Fraser),
        },
        night_deaths={
            2: You,
            3: Josh,
            4: Dan,
        },
        hidden_characters=[Poisoner, ScarletWoman, Baron, Spy, Imp, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Ravenkeeper, Librarian, Poisoner, Drunk, Chef, Investigator, Butler,
            Imp, Empath),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT78():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1ttxhpb/weekly_puzzle_78_its_pronounced_eefa/

    You, Charlotte, Fraser, Jasmine, Matt, Sarah, Dan, Aoife, Oscar = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Undertaker, night_info={
                2: Undertaker.Ping(Matt, Butler),
                3: Undertaker.Ping(Jasmine, ScarletWoman),
            }),
            Player('Charlotte', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Aoife, Fraser, demon=False),
                2: FortuneTeller.Ping(Charlotte, Oscar, demon=False),
                3: FortuneTeller.Ping(Charlotte, Sarah, demon=False),
                4: FortuneTeller.Ping(Aoife, Fraser, demon=True),
            }),
            Player('Fraser', claim=Slayer, day_info={
                4: Slayer.Shot(Charlotte, died=False),
            }),
            Player('Jasmine', claim=Chef, night_info={
                1: Chef.Ping(1),
            }),
            Player('Matt', claim=Butler),
            Player('Sarah', claim=Investigator, night_info={
                1: Investigator.Ping(Aoife, Fraser, Baron),
            }),
            Player('Dan', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Sarah, Poisoner),
            }),
            Player('Aoife', claim=Recluse),
            Player('Oscar', claim=Saint),
        ],
        day_events={
            1: Execution(Matt),
            2: Execution(Jasmine),
            3: Execution(You),
        },
        night_deaths={
            2: Dan,
            3: Oscar,
            4: Sarah,
        },
        hidden_characters=[Imp, Poisoner, ScarletWoman, Baron, Spy, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Drunk, FortuneTeller, Baron, Chef, Butler, Investigator, Imp, Recluse,
            Saint),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT79():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1u30acu/weekly_puzzle_79_erudition_lesson/

    You, Edd, Goose, Seb, Louisa, Marc, Marsh, Chris = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Savant, day_info={
                1: Savant.Ping(
                    ExactlyN(3, [
                        IsInPlay(Mathematician),
                        IsInPlay(Juggler),
                        IsInPlay(Vigormortis),
                        IsInPlay(NoDashii)
                    ]),
                    ExactlyN(2, [
                        IsCategory(Edd, Townsfolk),
                        IsCategory(Louisa, Townsfolk),
                        IsCategory(Chris, Townsfolk)
                    ])
                ),
                2: Savant.Ping(
                    ExactlyN(2, [IsEvil(Edd), IsEvil(Marc), IsEvil(Chris)]),
                    LongestRowOfTownsfolk(length=2),
                ),
                3: Savant.Ping(
                    CharacterTypesAmongPlayers([Seb, Louisa, Marc, Chris], 3),
                    CharacterIsNextToCharacter(Vigormortis, Mutant)
                ),
            }),
            Player('Edd', claim=Sweetheart),
            Player('Goose', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Marc),
                2: SnakeCharmer.Choice(Seb),
                3: SnakeCharmer.Choice(Marsh),
            }),
            Player('Seb', claim=Seamstress, night_info={
                1: Seamstress.Ping(Chris, You, same=False),
            }),
            Player('Louisa', claim=Artist, day_info={
                2: Artist.Ping(~IsCategory(Goose, Townsfolk)),
            }),
            Player('Marc', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(1),
            }),
            Player('Marsh', claim=Mathematician, night_info={
                1: Mathematician.Ping(0),
                2: Mathematician.Ping(1),
                3: Mathematician.Ping(2),
            }),
            Player('Chris', claim=Juggler, night_info={
                2: Juggler.Ping(1),
            }, day_info={
                1: Juggler.Juggle(
                    {You: FangGu, Edd: Vigormortis, Marc: Mutant}
                ),
            }),
        ],
        day_events={
            1: Execution(Edd),
            2: [
                Dies(player=Chris, after_nominating=True),
                Execution(Louisa),
            ],
        },
        night_deaths={
            2: Seb,
            3: Marc,
        },
        hidden_characters=[FangGu, Vigormortis, Vortox, NoDashii, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Savant, Sweetheart, Vortox, Seamstress, Witch, Clockmaker,
            Mathematician, Juggler),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT80():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1u865jx/weekly_puzzle_80_the_x_factor/

    You, Sarah, Charlotte, Fraser, Olivia, Matt, Hannah, Tom, Aoife = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Investigator, night_info={
                1: Investigator.Ping(Fraser, Hannah, Xaan),
            }),
            Player('Sarah', claim=Butler),
            Player('Charlotte', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(You, Fraser, demon=False),
                2: FortuneTeller.Ping(Charlotte, Olivia, demon=False),
                3: FortuneTeller.Ping(Charlotte, Aoife, demon=True),
                4: FortuneTeller.Ping(Sarah, Fraser, demon=False),
            }),
            Player('Fraser', claim=Undertaker, night_info={
                2: Undertaker.Ping(You, Investigator),
                3: Undertaker.Ping(Matt, Recluse),
                4: Undertaker.Ping(Hannah, Chef),
            }),
            Player('Olivia', claim=Ravenkeeper, night_info={
                3: Ravenkeeper.Ping(Charlotte, FortuneTeller),
            }),
            Player('Matt', claim=Recluse),
            Player('Hannah', claim=Chef, night_info={
                1: Chef.Ping(0),
            }),
            Player('Tom', claim=Empath, night_info={
                1: Empath.Ping(0),
            }),
            Player('Aoife', claim=Saint),
        ],
        day_events={
            1: Execution(You),
            2: Execution(Matt),
            3: Execution(Hannah),
        },
        night_deaths={
            2: Tom,
            3: Olivia,
            4: Aoife,
        },
        hidden_characters=[Imp, Spy, ScarletWoman, Xaan, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Investigator, Imp, Drunk, Xaan, Ravenkeeper, Recluse, Chef, Empath,
            Saint),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_NQT90():
    # https://www.reddit.com/r/BloodOnTheClocktower/comments/1wkib2v/weekly_puzzle_90_last_liar_standing/

    You, Dan, Anna, Aoife, Fraser, Tom, Jasmine, Olivia, Matt = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Aoife, Aoife, demon=False),
            }),
            Player('Dan', claim=Golem),
            Player('Anna', claim=Juggler, night_info={
                2: Juggler.Ping(1),
            }, day_info={
                1: Juggler.Juggle({Jasmine: Drunk, Matt: Drunk}),
            }),
            Player('Aoife', claim=Empath, night_info={
                1: Empath.Ping(0),
            }),
            Player('Fraser', claim=Librarian, night_info={
                1: Librarian.Ping(Tom, Olivia, Drunk),
            }),
            Player('Tom', claim=Recluse),
            Player('Jasmine', claim=TownCrier,
                day_info={
                    1: TownCrier.Nominators([Aoife, Tom]),
                    2: TownCrier.Nominators([Fraser, Tom]),
                },
                night_info={
                    2: TownCrier.Ping(False),
                    3: TownCrier.Ping(False),
                },
            ),
            Player('Olivia', claim=Saint),
            Player('Matt', claim=Chambermaid, night_info={
                1: Chambermaid.Ping(Aoife, Olivia, 0),
                2: Chambermaid.Ping(Dan, Fraser, 0),
                3: Chambermaid.Ping(Fraser, Tom, 1),
                4: Chambermaid.Ping(Fraser, Tom, 0),
            }),
        ],
        day_events={
            1: [
                Dies(player=Olivia, after_nominating=False, after_nominated_by=Dan),
                Execution(You),
            ],
            2: Execution(Anna),
        },
        night_deaths={
            2: Aoife,
            3: Dan,
            4: Jasmine,
        },
        hidden_characters=[Imp, Spy, Xaan, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (FortuneTeller, Golem, Juggler, Empath, Librarian, Imp,
             TownCrier, Spy, Drunk),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_NQT97():
    # URL: TODO

    You, Fraser, Oscar, Anna, Dan, Sula, Josh, Hannah, Tom, Charlotte = range(10)
    puzzle = Puzzle(
        players=[
            Player('You', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Tom, Anna, demon=False),
                2: FortuneTeller.Ping(Sula, You, demon=False),
                3: FortuneTeller.Ping(Hannah, You, demon=True),
                4: FortuneTeller.Ping(Fraser, Tom, demon=False),
            }),
            Player('Fraser', claim=Undertaker, night_info={
                2: Undertaker.Ping(Josh, Chef),
                3: Undertaker.Ping(Hannah, Investigator),
                4: Undertaker.Ping(Sula, Poisoner),
            }),
            Player('Oscar', claim=Slayer, day_info={
                4: Slayer.Shot(Fraser, died=False),
            }),
            Player('Anna', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Hannah, ScarletWoman),
            }),
            Player('Dan', claim=Librarian, night_info={
                1: Librarian.Ping(None),
            }),
            Player('Sula', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(You, Oscar, Slayer),
            }),
            Player('Josh', claim=Chef, night_info={
                1: Chef.Ping(2),
            }),
            Player('Hannah', claim=Investigator, night_info={
                1: Investigator.Ping(You, Anna, Poisoner),
            }),
            Player('Tom', claim=Empath, night_info={
                1: Empath.Ping(2),
                2: Empath.Ping(0),
            }),
            Player('Charlotte', claim=Recluse),
        ],
        day_events={
            1: Execution(Josh),
            2: Execution(Hannah),
            3: Execution(Sula),
        },
        night_deaths={
            2: Anna,
            3: Tom,
            4: Dan,
            5: You,
        },
        hidden_characters=[Imp, Baron, Poisoner, ScarletWoman, Spy, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (FortuneTeller, Poisoner, Slayer, Ravenkeeper, Librarian, Washerwoman,
            Chef, ScarletWoman, Empath, Imp),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_josef_yes_but_dont():
    # A puzzle that relies on the ScarletWoman catching a Recluse death
    You, Ali, Edd, Riley, Adam, Gina, Katharine, Tom, Zak, Jodie, _ = range(11)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Ravenkeeper, night_info={
                3: Ravenkeeper.Ping(Zak, Soldier),
            }),
            Player('Ali', claim=Slayer, day_info={
                1: Slayer.Shot(Riley, died=False),
            }),
            Player('Edd', claim=Saint),
            Player('Riley', claim=Investigator, night_info={
                1: Investigator.Ping(Katharine, Jodie, ScarletWoman),
            }),
            Player('Adam', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(You, Ali, True),
                2: FortuneTeller.Ping(Jodie, Katharine, True),
                3: FortuneTeller.Ping(Tom, Zak, True),
            }),
            Player('Gina', claim=Recluse),
            Player('Katharine', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(1),
                3: Empath.Ping(1),
            }),
            Player('Tom', claim=Undertaker, night_info={
                2: Undertaker.Ping(Gina, Imp),
                3: Undertaker.Ping(Jodie, Slayer),
            }),
            Player('Zak', claim=Soldier),
            Player('Jodie', claim=Chef, night_info={
                1: Chef.Ping(0),
            }),
            Player('Jesal', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Katharine, Zak, Empath),
            })
        ],
        day_events={
            1: Execution(Gina),
            2: Execution(Jodie),
        },
        night_deaths={2: Edd, 3: You},
        hidden_characters=[Imp, Spy, ScarletWoman],
        hidden_self=[],
        deduplicate_initial_characters=True,
    )
    solutions = (
        (Ravenkeeper, Slayer, Imp, Investigator, FortuneTeller, Recluse, Empath,
            Spy, Soldier, ScarletWoman, Washerwoman),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_josef_lunatic():
    # Test puzzle, have you really been Fang Gu jumped or is that
    # just your Lunacy talking?
    You, Tom, Nicola, Tristan, Katharine, Lloyd, Ian, Charlie = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Imp, night_info={
                3: CharacterChange(FangGu),
            }),
            Player('Tom', claim=Ravenkeeper, night_info={
                3: Ravenkeeper.Ping(Lloyd, Dreamer),
            }),
            Player('Nicola', claim=Soldier),
            Player('Tristan', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(You, Tom, demon=True),
                2: FortuneTeller.Ping(Lloyd, Charlie, demon=True),
                3: FortuneTeller.Ping(You, Ian, demon=True),
            }),
            Player('Katharine', claim=Golem, night_info={
                2: NightWatchman.Ping(Charlie),
            }),
            Player('Lloyd', claim=Dreamer, night_info={
                1: Dreamer.Ping(Katharine, Golem, FangGu),
            }),
            Player('Ian', claim=Seamstress, night_info={
                1: Seamstress.Ping(Tristan, Katharine, same=True),
            }),
            Player('Charlie', claim=NightWatchman, night_info={
                2: NightWatchman.Choice(Katharine),
            }),
        ],
        day_events={
            1: [
                Dies(player=Ian, after_nominated_by=Katharine),
                Execution(Lloyd),
            ],
            2: Execution(Nicola),
        },
        night_deaths={2: Katharine, 3: Tom},
        hidden_characters=[FangGu, Imp, Boffin, Spy, Lunatic],
        hidden_self=[Lunatic],
    )
    solutions = ((Lunatic, FangGu, Boffin, FortuneTeller, Golem, Dreamer,
                   Seamstress, NightWatchman),)
    solutions_endchars = ((FangGu, FangGu, Boffin, FortuneTeller, Golem, 
                            Dreamer, Seamstress, NightWatchman),)
    return PuzzleDef(puzzle, solutions, solutions_endchars)

def puzzle_nikhilvyas27():
    # nikhilvyas27: https://discord.com/channels/569683781800296501/854891541969109033/1452031978999255166

    You, Holly, Emily, Clara, Flora, Xavi, Val, Nick = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Undertaker, night_info={
                2: Undertaker.Ping(Val, Goblin),
            }),
            Player('Holly', claim=Investigator, night_info={
                1: Investigator.Ping(Val, Nick, Goblin)
            }),
            Player('Emily', claim=Goblin),
            Player('Clara', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Xavi, Drunk)
            }),
            Player('Flora', claim=NoDashii, night_info={
                1: CharacterChange(SnakeCharmer),
            }),
            Player('Xavi', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(1),
            }),
            Player('Val', claim=Chef, night_info={
                1: Chef.Ping(0)
            }),
            Player('Nick', claim=Recluse),
        ],
        day_events={1: Execution(Val)},
        night_deaths={2: Clara},
        hidden_characters=[Goblin, Drunk, Imp, NoDashii],
        also_on_script=[SnakeCharmer],
        hidden_self=[Drunk],
    )
    solutions = (
        (Drunk, Investigator, SnakeCharmer, Ravenkeeper, NoDashii, Empath, Chef, Goblin),
        (Undertaker, Drunk, SnakeCharmer, Ravenkeeper, NoDashii, Empath, Chef, Goblin),
    )
    solution_endchars = (
        (Drunk, Investigator, NoDashii, Ravenkeeper, SnakeCharmer, Empath, Chef, Goblin),
        (Undertaker, Drunk, NoDashii, Ravenkeeper, SnakeCharmer, Empath, Chef, Goblin),
    )
    return PuzzleDef(puzzle, solutions, solution_endchars=solution_endchars)

def puzzle_nikhilvyas28():
    # nikhilvyas28: https://discord.com/channels/569683781800296501/854891541969109033/1452031978999255166

    You, Quinn, Ugo, Ian, Viraj, Paige, Dan, Zoey = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Chef, night_info={
                1: Chef.Ping(2)
            }),
            Player('Matthew', claim=Ravenkeeper, night_info={
                3: Ravenkeeper.Ping(Dan, Imp)
            }),
            Player('Jasmine', claim=Imp, night_info={
                1: CharacterChange(SnakeCharmer),
            }),
            Player('Reggie', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Ian, Zoey, demon=False),
                2: FortuneTeller.Ping(You, Quinn, demon=False),
            }),
            Player('Matthew', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(You, Dan, Undertaker)
            }),
            Player('Oscar', claim=Librarian, night_info={
                1: Librarian.Ping(None)
            }),
            Player('Steve', claim=Undertaker, night_info={
                2: Undertaker.Ping(You, Chef),
                3: Undertaker.Ping(Ian, FortuneTeller),
            }),
            Player('Tom', claim=Recluse),  
        ],
        day_events={1: Execution(You), 2: Execution(Ian)},
        night_deaths={2: Paige, 3: Quinn},
        hidden_characters=[Goblin, Drunk, Imp, NoDashii],
        also_on_script=[SnakeCharmer],
        hidden_self=[Drunk],
    )
    solutions = (
        (Chef, Goblin, NoDashii, FortuneTeller, Washerwoman, Librarian,
            Undertaker, Recluse),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_ali_adversarial1():
    # A puzzle made by a hater.
    You, Edd, Riley, Gina, Adam, Katharine, Chris, Josef = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Shugenja, night_info={
                1: Shugenja.Ping(clockwise=False)
            }),
            Player('Edd', claim=Noble, night_info={
                1: Noble.Ping(You, Riley, Katharine),
            }),
            Player('Riley', claim=Seamstress, night_info={
                2: Seamstress.Ping(Adam, Chris, same=False),
            }),
            Player('Gina', claim=Investigator, night_info={
                1: Investigator.Ping(Adam, Josef, Goblin),
            }),
            Player('Adam', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(You, Riley, Seamstress),
            }),
            Player('Katharine', claim=Knight, night_info={
                1: Knight.Ping(Chris, Josef),
            }),
            Player('Chris', claim=Seamstress, night_info={
                2: Seamstress.Ping(Riley, Josef, same=True),
            }),
            Player('Josef', claim=Chambermaid, night_info={
                1: Chambermaid.Ping(Riley, Chris, 2),
                2: Chambermaid.Ping(Riley, Chris, 2),
                3: Chambermaid.Ping(Riley, Chris, 0),
            }),
        ],
        day_events={
            1: Execution(Edd),
            2: Execution(Gina)
        },
        night_deaths={2: Adam, 3: Katharine},
        hidden_characters=[Imp, Goblin, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Shugenja, Noble, Imp, Investigator, Drunk, Knight, Seamstress, Goblin),
    )
    return PuzzleDef(puzzle, solutions)


def puzzle_ali_adversarial2():
    # A puzzle made by a hater.
    You, Gina, Chris, Adam, Riley, Edd, Josef, Katharine = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        Gina: Imp,
                        Adam: Seamstress,
                        Edd: Washerwoman,
                        Josef: Goblin,
                        Katharine:Goblin,
                    })
                },
                night_info={2: Juggler.Ping(1)}
            ),
            Player('Gina', claim=Seamstress, night_info={
                2: Seamstress.Ping(Chris, Josef, same=False),
            }),
            Player('Chris', claim=Shugenja, night_info={
                1: Shugenja.Ping(clockwise=False)
            }),
            Player('Adam', claim=Seamstress, night_info={
                2: Seamstress.Ping(Edd, Josef, same=False),
            }),
            Player('Riley', claim=Knight, night_info={
                1: Knight.Ping(Chris, Josef),
            }),
            Player('Edd', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Gina, Adam, Seamstress),
            }),
            Player('Josef', claim=Noble, night_info={
                1: Noble.Ping(Chris, Riley, Katharine),
            }),
            Player('Katharine', claim=Chambermaid, night_info={
                1: Chambermaid.Ping(Adam, Edd, 1),
                2: Chambermaid.Ping(Adam, Edd, 2),
                3: Chambermaid.Ping(Gina, Josef, 0),
            }),
        ],
        day_events={
            1: Execution(Chris),
            2: Execution(Adam)
        },
        night_deaths={2: Riley, 3: You},
        hidden_characters=[Imp, Goblin, Drunk],
        hidden_self=[Drunk],
    )
    solutions = ((
        Juggler, Goblin, Shugenja, Seamstress, Knight, Imp, Drunk, Chambermaid
    ),)
    return PuzzleDef(puzzle, solutions)


def puzzle_nqt_sw_test():
    # A discord user requested a puzzle requiring a SW to catch an Imp,
    # NQT kindly obliged with this test case.
    # https://discord.com/channels/569683781800296501/854891541969109033/1395410749114941451
    You, Tom, Fraser, Aoife, Dan, Adam, Jasmine, Matthew = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Aoife, Dan, Ravenkeeper)
            }),
            Player('Tom', claim=Empath, night_info={
                1: Empath.Ping(2),
                2: Empath.Ping(2),
            }),
            Player('Fraser', claim=Undertaker, night_info={
                2: Undertaker.Ping(Adam, Investigator),
            }),
            Player('Aoife', claim=Slayer, day_info={
                3: Slayer.Shot(You, died=False),
            }),
            Player('Dan', claim=Ravenkeeper, night_info={
                2: Ravenkeeper.Ping(Jasmine, Librarian)
            }),
            Player('Adam', claim=Investigator, night_info={
                1: Investigator.Ping(Dan, Matthew, ScarletWoman)
            }),
            Player('Jasmine', claim=Librarian, night_info={
                1: Librarian.Ping(Fraser, Matthew, Drunk)
            }),
            Player('Matthew', claim=Chef, night_info={
                1: Chef.Ping(0)
            }),
        ],
        day_events={1: Execution(Adam), 2: Execution(Tom)},
        night_deaths={2: Dan, 3: Fraser},
        hidden_characters=[Imp, ScarletWoman, Spy, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Washerwoman, Imp, Drunk, Slayer, Ravenkeeper, Investigator, Librarian,
            ScarletWoman),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_nqt_snv_test1():
    # NQT posts 4 test SnV puzles in discord
    # https://discord.com/channels/569683781800296501/854891541969109033/1414301215373791242

    You, Josh, Tim, Olivia, Matthew, Oscar, Fraser, Aoife = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Dreamer, night_info={
                1: Dreamer.Ping(Tim, Artist, NoDashii),
            }),
            Player('Josh', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Fraser),
                2: SnakeCharmer.Choice(Olivia),
                3: SnakeCharmer.Choice(Matthew),
            }),
            Player('Tim', claim=Artist, day_info={
                2: Artist.Ping(IsInPlay(FangGu))
            }),
            Player('Olivia', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: NoDashii,
                        Tim: Witch,
                        Matthew: Mutant,
                        Oscar: Mathematician,
                        Fraser: Witch
                    })
                },
                night_info={2: Juggler.Ping(3)}
            ),
            Player('Matthew', claim=Klutz),
            Player('Oscar', claim=Mathematician, night_info={
                1: Mathematician.Ping(0),
                2: Mathematician.Ping(2),
                3: Mathematician.Ping(1),
            }),
            Player('Fraser', claim=Oracle, night_info={
                2: Oracle.Ping(1),
            }),
            Player('Aoife', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(3)
            }),
        ],
        day_events={
            1: Execution(You),
            2:[
                Dies(player=Olivia, after_nominating=True),
                Execution(Fraser),
            ],
        },
        night_deaths={2: Aoife, 3: Tim},
        hidden_characters=[FangGu, Vigormortis, NoDashii, Vortox, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Dreamer, SnakeCharmer, Artist, Witch, Klutz, Mutant, Oracle, FangGu),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_nqt_snv_test2():
    # NQT posts 4 test SnV puzles in discord
    # https://discord.com/channels/569683781800296501/854891541969109033/1414301215373791242

    You, Steph, Tom, Olivia, Fraser, Anna, Josh, Aoife = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(3)
            }),
            Player('Steph', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        Tom: Witch,
                        Fraser: Artist,
                        Anna: Vortox,
                        Josh: Oracle,
                    })
                },
                night_info={2: Juggler.Ping(4)}
            ),
            Player('Tom', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Aoife),
                2: SnakeCharmer.Choice(Fraser),
            }),
            Player('Olivia', claim=Mathematician, night_info={
                1: Mathematician.Ping(0),
            }),
            Player('Fraser', claim=Artist, day_info={
                3: Artist.Ping(IsInPlay(NoDashii))
            }),
            Player('Anna', claim=Klutz),
            Player('Josh', claim=Oracle, night_info={
                2: Oracle.Ping(0),
            }),
            Player('Aoife', claim=Dreamer, night_info={
                1: Dreamer.Ping(Steph, Juggler, FangGu),
                2: Dreamer.Ping(You, Mutant, NoDashii),
            }),
        ],
        day_events={
            1: Execution(You),
            2:[
                Dies(player=Josh, after_nominating=True),
                Execution(Tom),
            ],
        },
        night_deaths={2: Olivia, 3: Aoife},
        hidden_characters=[FangGu, Vigormortis, NoDashii, Vortox, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Clockmaker, Mutant, SnakeCharmer, Mathematician, Artist, Vortox, Witch,
            Dreamer),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_nqt_snv_test3():
    # NQT posts 4 test SnV puzles in discord
    # https://discord.com/channels/569683781800296501/854891541969109033/1414301215373791242

    You, Tim, Matthew, Dan, Aoife, Josh, Fraser, Hannah = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Artist, day_info={
                2: Artist.Ping(~IsCategory(Josh, Demon))
            }),
            Player('Tim', claim=Oracle, night_info={
                2: Oracle.Ping(1),
            }),
            Player('Matthew', claim=Klutz),
            Player('Dan', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Tim),
                2: SnakeCharmer.Choice(Josh),
                3: SnakeCharmer.Choice(Matthew),
            }),
            Player('Aoife', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(4)
            }),
            Player('Josh', claim=Juggler,
                day_info={1: Juggler.Juggle({Matthew: Mutant, Hannah: Dreamer})},
                night_info={2: Juggler.Ping(1)},
            ),
            Player('Fraser', claim=Mathematician, night_info={
                1: Mathematician.Ping(0),
            }),
            Player('Hannah', claim=Dreamer, night_info={
                1: Dreamer.Ping(Dan, SnakeCharmer, NoDashii),
                2: Dreamer.Ping(Tim, Oracle, Vigormortis),
            }),
        ],
        day_events={
            1: Execution(Fraser),
            2:[
                Dies(player=Hannah, after_nominating=True),
                Execution(Tim),
            ],
        },
        night_deaths={2: Aoife, 3: You},
        hidden_characters=[FangGu, Vigormortis, NoDashii, Vortox, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Artist, Oracle, Vigormortis, SnakeCharmer, Witch, Juggler,
            Mathematician, Dreamer),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_nqt_snv_test4():
    # NQT posts 4 test SnV puzles in discord
    # https://discord.com/channels/569683781800296501/854891541969109033/1414301215373791242

    You, Oscar, Jasmine, Fraser, Sarah, Matthew, Anna, Tim = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Jasmine),
            }),
            Player('Oscar', claim=Dreamer, night_info={
                1: Dreamer.Ping(Sarah, Mutant, NoDashii),
            }),
            Player('Jasmine', claim=Klutz),
            Player('Fraser', claim=Oracle, night_info={
                2: Oracle.Ping(1),
            }),
            Player('Sarah', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(4)
            }),
            Player('Matthew', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: FangGu,
                        Oscar: NoDashii,
                        Jasmine: Klutz,
                        Anna: FangGu,
                        Tim: Mathematician,
                    })
                },
                night_info={2: Juggler.Ping(0)}
            ),
            Player('Anna', claim=Artist, day_info={
                2: Artist.Ping(~IsCategory(Jasmine, Demon))
            }),
            Player('Tim', claim=Mathematician, night_info={
                1: Mathematician.Ping(1),
                2: Mathematician.Ping(1),
            }),
        ],
        day_events={
            1: Execution(You),
            2:[
                Dies(player=Anna, after_nominating=True),
                Execution(Tim),
            ],
        },
        night_deaths={2: Oscar, 3: Fraser},
        hidden_characters=[FangGu, Vigormortis, NoDashii, Vortox, Witch, Mutant],
        hidden_self=[],
    )
    solutions = ((
        SnakeCharmer, Dreamer, Klutz, Oracle, NoDashii, Juggler, Artist, Witch
    ),)
    return PuzzleDef(puzzle, solutions)

def puzzle_nqt_uncommon_vig_solution():
    # NQT posts an example to Discord of an elusive puzzle where Vig is the solution.
    # https://discord.com/channels/569683781800296501/854891541969109033/1416755128727371787

    You, Olivia, Fraser, Matthew, Sarah, Tom, Adam, Dan = range(8)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Seamstress, night_info={
                2: Seamstress.Ping(Fraser, Tom, same=True),
            }),
            Player('Olivia', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(4)
            }),
            Player('Fraser', claim=Dreamer, night_info={
                1: Dreamer.Ping(You, Seamstress, NoDashii),
                2: Dreamer.Ping(Tom, Juggler, Witch),
            }),
            Player('Matthew', claim=Artist, day_info={
                1: Artist.Ping(~IsCategory(Olivia, Townsfolk))
            }),
            Player('Sarah', claim=Oracle, night_info={
                2: Oracle.Ping(1),
            }),
            Player('Tom', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: Seamstress,
                        Olivia: Mutant,
                        Fraser: Vigormortis,
                        Sarah: Oracle,
                        Dan: FangGu,
                    })
                },
                night_info={2: Juggler.Ping(0)}
            ),
            Player('Adam', claim=Mathematician, night_info={
                1: Mathematician.Ping(1),
            }),
            Player('Dan', claim=SnakeCharmer, night_info={
                1: SnakeCharmer.Choice(Adam),
                2: SnakeCharmer.Choice(Fraser),
                3: SnakeCharmer.Choice(Tom),
            }),
        ],
        day_events={
            1: Execution(Matthew),
            2: [
                Dies(player=Fraser, after_nominating=True),
                Execution(Sarah),
            ],
        },
        night_deaths={2: Adam, 3: You},
        hidden_characters=[FangGu, Vigormortis, NoDashii, Vortox, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Seamstress, Vigormortis, Dreamer, Artist, Oracle, Juggler, Witch,
            SnakeCharmer),
    )
    return PuzzleDef(puzzle, solutions)

def puzzle_emerald_snv():
    # Puzzle set during Aus Clocktower Con 2025
    You, Tesso, Beardy, Emerald, Alanna, Aero, Sam, Theo, Karen = range(9)
    puzzle = Puzzle(
        players=[
            Player('You', claim=Klutz),
            Player('Tesso', claim=Clockmaker, night_info={
                1: Clockmaker.Ping(2)
            }),
            Player('Beardy', claim=Seamstress, night_info={
                1: Seamstress.Ping(Sam, Emerald, same=True)
            }),
            Player('Emerald', claim=Flowergirl,
                day_info={
                    1: Flowergirl.Voters([Tesso, Beardy, Emerald, Alanna, Aero, Sam]),
                    2: Flowergirl.Voters([Emerald, Alanna, Sam, Theo, Karen]),
                    3: Flowergirl.Voters([Beardy, Karen, Tesso]),
                },
                night_info={
                    2: Flowergirl.Ping(True),
                    3: Flowergirl.Ping(False),
                    4: Flowergirl.Ping(True),
                }
            ),
            Player('Alanna', claim=Oracle, night_info={
                2: Oracle.Ping(0),
                3: Oracle.Ping(1),
            }),
            Player('Aero', claim=Artist, day_info={
                1: Artist.Ping(
                    IsCharacter(You, NoDashii)
                    | IsCharacter(Tesso, NoDashii)
                    | IsCharacter(Beardy, NoDashii)
                    | IsCharacter(Emerald, NoDashii)
                    | IsCharacter(Alanna, NoDashii)
                )
            }),
            Player('Sam', claim=Juggler,
                day_info={
                    1: Juggler.Juggle({
                        You: Klutz,
                        Alanna: Witch,
                        Beardy: Witch,
                        Theo: Savant,
                        Alanna: Mutant,
                    })
                },
                night_info={2: Juggler.Ping(3)},
            ),
            Player('Theo', claim=Savant, day_info={
                1: Savant.Ping(
                    IsCategory(Karen, Outsider) ^ IsCategory(Sam, Outsider),
                    # IsInPlay(Cerenovus),  # Must be witch, so don't bother
                    IsEvil(You)
                ),
                2: Savant.Ping(
                    IsInPlay(Vigormortis),
                    LongestRowOfTownsfolk(minimum=4),
                )
            }),
            Player('Karen', claim=Mathematician, night_info={
                1: Mathematician.Ping(0),
                2: Mathematician.Ping(1),
                3: Mathematician.Ping(1),
                4: Mathematician.Ping(0),
            }),
        ],
        day_events={
            1: [
                Dies(player=You, after_nominating=True),
                Klutz.Choice(player=You, choice=Alanna),
                Execution(Aero),
            ],
            2: Execution(Sam),
            3: Execution(You),
        },
        night_deaths={2: Tesso, 3: Theo, 4: Alanna},
        hidden_characters=[NoDashii, Vortox, FangGu, Vigormortis, Witch, Mutant],
        hidden_self=[],
    )
    solutions = (
        (Klutz, Clockmaker, Witch, NoDashii, Oracle, Artist, Juggler, Savant,
            Mutant),
    )
    return PuzzleDef(puzzle, solutions)


def _puzzle_emerald_tb():
    # Puzzle set during Aus Clocktower Con 2025
    (
        You, Reggie, Evin, Steve, BenB, Claire, Lachlan, Amy, Steffen,
        BenD, Jamie, Andy
    ) = range(12)

    puzzle = Puzzle(
        players=[
            Player('You', claim=Librarian, night_info={
                1: Librarian.Ping(BenD, Jamie, Drunk),
            }),
            Player('Reggie', claim=FortuneTeller, night_info={
                1: FortuneTeller.Ping(Evin, BenD, demon=True),
                2: FortuneTeller.Ping(Lachlan, Steffen, demon=True),
                3: FortuneTeller.Ping(Steve, Jamie, demon=False),
                4: FortuneTeller.Ping(Amy, Reggie, demon=True),
            }),
            Player('Evin', claim=Virgin, day_info={
                1: UneventfulNomination(You)
            }),
            Player('Steve', claim=Undertaker, night_info={
                2: Undertaker.Ping(Steffen, Poisoner),
                3: Undertaker.Ping(You, Poisoner),
                4: Undertaker.Ping(BenD, Imp),
                5: Undertaker.Ping(Reggie, FortuneTeller),
            }),
            Player('BenB', claim=Empath, night_info={
                1: Empath.Ping(0),
                2: Empath.Ping(0),
                3: Empath.Ping(1),
            }),
            Player('Claire', claim=Washerwoman, night_info={
                1: Washerwoman.Ping(Reggie, Andy, FortuneTeller),
            }),
            Player('Lachlan', claim=Butler),
            Player('Amy', claim=Soldier),
            Player('Steffen', claim=Chef, night_info={
                1: Chef.Ping(2),
            }),
            Player('BenD', claim=Virgin, day_info={
                3: UneventfulNomination(Jamie)
            }),
            Player('Jamie', claim=Investigator, night_info={
                1: Investigator.Ping(Andy, Steffen, Poisoner),
            }),
            Player('Andy', claim=Ravenkeeper, night_info={
                3: Ravenkeeper.Ping(Amy, Imp)
            }),

        ],
        day_events={
            1: Execution(Steffen),
            2: Execution(You),
            3: Execution(BenD),
            4: Execution(Reggie),
        },
        night_deaths={2: Evin, 3: Andy, 4: BenB, 5: Lachlan, 6: Amy},
        hidden_characters=[Imp, Poisoner, Baron, Spy, ScarletWoman, Drunk],
        hidden_self=[Drunk],
    )
    solutions = (
        (Librarian, FortuneTeller, Imp, Spy, Empath, Washerwoman, Butler,
            Poisoner, Chef, Virgin, Drunk, Ravenkeeper),
    )
    return PuzzleDef(puzzle, solutions)


def _puzzle_empty_template():
    # An empty puzzle template for you to populate

    You,  = range(1)
    puzzle = Puzzle(
        players=[
        ],
        day_events={},
        night_deaths={},
        hidden_characters=[],
        hidden_self=[],
    )
    solutions = ()
    raise ValueError("This puzzle should never be run")


def assert_solutions(
    puzzle_def: PuzzleDef,
    testcase: unittest.TestCase = None,
) -> tuple[list[State], bool]:
    """Solve a puzzle_def and assert the solutions fit the constraints."""
    if puzzle_def.solve_override is None:
        worlds = list(solve(puzzle_def.puzzle))
    else:
        worlds = list(puzzle_def.solve_override)

    if puzzle_def.solution_endchars is None:
        output = set(w.initial_characters for w in worlds)
        target = set(puzzle_def.solutions)
    else:
        output = set(
            (w.initial_characters, tuple(type(p.character) for p in w.players))
            for w in worlds
        )
        target = set(zip(puzzle_def.solutions, puzzle_def.solution_endchars))

    success = (output == target)
    if testcase is not None:
        testcase.assertEqual(output, target)

    if puzzle_def.solution_condition is not None:
        for world in worlds:
            result = puzzle_def.solution_condition(world)
            success &= puzzle_def.solution_condition(world)
            if testcase is not None:
                testcase.assertTrue(result)

    return worlds, success


if __name__ == '__main__':
    # Running this file will solve a puzzle of your choice, because why not?
    import argparse
    import multiprocessing
    import sys
    multiprocessing.freeze_support()
    multiprocessing.set_start_method('spawn')

    PREFIXES = ('puzzle_', '_puzzle_')
    puzzle_names = [
        full_name[len(prefix):]
        for full_name in dir() for prefix in PREFIXES
        if full_name.startswith(prefix)
    ]
    parser = argparse.ArgumentParser()
    parser.add_argument('puzzle_name', choices=puzzle_names, nargs='?', default='1')
    parser.add_argument('--fast', action='store_true', help='Use the C++ solver backend')
    args = parser.parse_args(sys.argv[1:])

    if args.fast:
        set_fast_backend(True)

    for prefix in PREFIXES:
        factory = globals().get(f'{prefix}{args.puzzle_name}', None)
        if factory is not None:
            puzzle_def = factory()

    if isinstance(puzzle_def.puzzle, Puzzle):
        print(puzzle_def.puzzle)
    else:
        for puzzle in puzzle_def.puzzle:
            print(puzzle)

    print('\nSolving...')
    worlds, success = assert_solutions(puzzle_def)

    if success:
        print(f'Success, found the following {len(worlds)} worlds.\n')
    else:
        print('\033[31;1mERROR - Mismatch with desired Solutions:\033[0m')
        for solution in puzzle_def.solutions:
            print(f"Solution: [{','.join(c.__name__ for c in solution)}]")
        print('\033[31;1mActually found:\033[0m')

    for world in worlds:
        print(world)
