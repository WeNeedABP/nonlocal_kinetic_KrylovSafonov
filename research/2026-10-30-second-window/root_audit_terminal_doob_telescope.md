# Audit of the terminal Doob entropy telescope

Date: 2026-10-30. Reviewer: `/root`.
Source: `clock_terminal_doob_entropy_telescope.md`, frozen Git blob
`964b6c819c192f297abdef3a1b6b4aca9429a656`.
Verdict: **NO GAP FOUND in the stated auxiliary scope**. This is a
mathematical reconstruction, not formal verification. The physical
discounted-cohort current and its spatial trace remain unproved.

## 1. The filtration and the nonnormalized energy

Fix the terminal physical time and condition on the complete common
q-clock. SLC/OBC and the UMR endpoint attachment retain an adapted
continuous operational velocity martingale. At a bridge, condition on
the incoming original history and the current flag. The remaining
original terminal payoff depends on the auxiliary bridge only through
its original endpoint. The conditional endpoint payoff b is therefore
propagated by the SAME Markov Stein semigroup, with no change of the
physical endpoint law.

For 0<=F<=1, its actual Doob projection B has bridge current
p_u C_u grad h_u. The EWB identity is

    integral J^T C^(-1) J / (p_u h_u)
      =2 [integral p b log b - m log m],  m=integral p b.

The population is not divided by m. Consequently neither inverse
acceptance probability nor the clock length appears. This point is
essential when rare accepted births are used.

The right endpoint before any additional original-information
revelation has value b(w); it need not equal the Doob projection after
that revelation. Convexity of x log x makes the omitted revelation
increment nonnegative. The same is true for independent flags and all
other retained information. Thus a finite ordered collection of bridge
intervals costs at most twice the total terminal entropy increment.
Monotone convergence over finite subsets, rather than a nonexistent
successor ordering of infinite activity, proves the full sum bound.
Conditioning on the complete clock is then averaged using Jensen at the
initial Doob value. This gives 2 Ent(F), and not a sum of per-atom bounds.

## 2. The global weighted weak equation

In Galilean coordinates the continuous state martingale is
Z=(Xhat-tau M,M), with dZ=L_tau dM and quadratic covariance absolutely
continuous in operational time. A bounded Doob martingale B may have
jumps and orthogonal martingale components. Kunita--Watanabe still
implies that its cross variation with Z is absolutely continuous in
operational time. On the complement of the open bridges this cross
variation has zero mass, since that complement has zero operational
Lebesgue measure. A jump of B multiplies a continuous, already measurable
state; its conditional expectation gives no weighted-state source.

The product formula for B phi(Z) therefore pastes the bridge weak
currents into the global equation. The diffusion term must retain the
B-weighted actual covariance, as DTE9 does. It is not replaced by the
unweighted conditional covariance. With DBP's upper q cutoff, expected
total clock is finite. Cauchy--Schwarz with the finite entropy energy
then pays the total current variation. The local statement without
that cutoff is correctly distinguished from global first moments.

## 3. Two weights and the old-posterior issue

For two endpoint posterior functions from the same symmetric semigroup,
differentiating the perspective b log(b/a) in both variables gives
one half the square of grad log(b/a), weighted by b and the Stein
matrix. Positive regularization and a>=1 justify zero b. The exact
conditional-history relative drift energy therefore telescopes to

    2 [E B log(B/A) - N log(N/M)],
    N=E B,  M=E A.

This is not, by itself, the energy of the projected relative current:
mixing histories introduces a posterior difference of the old drift.
DTE18 explicitly retains that bracket. The general C/h separate-energy
bound is valid by the cap and convex matrix perspectives.

For the DBP choice A=2-W_t the sharper cancellation is valid. W_t
counts ALL A-flagged atoms in a fixed common-q band; flags do not drive
the original process. Conditional on the complete q-clock, all future
relevant flags are independent of the original state path and the
attached bridge interiors. The current flag has already been revealed.
Hence the old endpoint payoff is constant on each bridge. Its gradient,
auxiliary drift, and the posterior bracket are exactly zero. This
argument would fail for endpoint-accepted birth counts or flag-dependent
original dynamics, and neither is used here.

For B=Z_h(t), B<=A/h and the finite base-channel rate bounds E B
uniformly. The full projected extra-current energy is therefore

    C N log(M/(hN)) <= C [1+log(1/h)].

The convention at N=0 is consistent. Common positive Gaussian
observations preserve the energy by conditional Jensen. The resulting
Young estimate consumes a real positive velocity Fisher term; it does
not supply that term or reverse ICE's anti-heat sign.

## 4. The exact limitation

At the chosen terminal physical time, these weighted measures equal
the actual recent and whole populations. At an earlier time, they are
weighted by conditional expectations of the TERMINAL variables. The
recent population includes conditional future births and future
discounts. It is not the physical n_h at that earlier time and obeys
no physical source/death balance there. Consequently this theorem
cannot be inserted into DLG by replacing intermediate families.

A two-time identity must still connect the terminal edge to the
physical discounted-cohort current while keeping incoming-history
currents, observation covariance changes, and the ordered spatial
limit. The finite energy of the additional Doob drift is established;
that remaining conversion is not.
