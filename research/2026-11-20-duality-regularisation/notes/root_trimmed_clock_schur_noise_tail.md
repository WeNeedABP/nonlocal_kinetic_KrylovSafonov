# A trimmed stable-clock bound for the spatial Schur noise

Date: 20 November 2026. Author: `/root`.
Identifier: **TCS34**. Status: proved auxiliary scalar-clock and common-Gaussian
geometry lemmas; independent reconstruction requested. These statements do not
assert spatial separation of the actual native populations.

## T1. The original clock and the second large contribution

Fix `a=sigma/2 in (0,1)` and an interval `(0,r]`. Let its positive stable
Poisson clock have intensity `du c_a Q^(-1-a)dQ`. Write

    S_j=sum_l u_l^j Q_l,   j=0,1,2,
    J=max_l Q_l,   R_trim=S_0-J,
    D=S_2-S_1^2/S_0.

The finite total mass and infinitely many atoms of the stable clock make the
largest atom well defined almost surely. Its time can be chosen measurably;
ties have probability zero. All assertions below also hold for finite
truncations and pass monotonically where appropriate. Constants may depend
on `a,c_a` and, for Gaussian assertions, `d`.

For every `z>0`,

    P(R_trim>z) <= C min(1,r^2 z^(-2a)).                    (T1)

Here is a direct factorial-moment proof requiring no moment of `S_0`.
Set `b_l=min(Q_l,z)` and `P_2=sum_(l!=k) b_l b_k`, with ordered pairs.
On `{R_trim>z}`, one has `P_2>=z^2`:

* If `J<=z`, then `sum Q_l^2<=J S_0`, so
  `P_2=S_0^2-sum Q_l^2>=S_0(S_0-J)>z^2`.
* If `J>z`, its capped size is `z`. The sum of the other capped sizes is
  at least `z`: either one of them is at least `z`, or their uncapped sum,
  which exceeds `z`, is unchanged. Ordered products with the largest atom
  alone therefore give `P_2>=2z^2`.

Campbell's factorial moment identity and Tonelli give

    E P_2 = r^2 (int_0^infinity min(Q,z)nu_a(dQ))^2
          = [c_a/(a(1-a))]^2 r^2 z^(2-2a).

Markov's inequality proves T1. Only a capped first moment and a factorial
second moment are used; the infinite full clock mean never enters.

## T2. Schur complement and the sharp two-contribution scale

Weighted variance minimization gives

    D = min_c sum_l Q_l (u_l-c)^2 <= r^2 R_trim,            (T2)

by choosing `c` to be the time of the largest atom. In particular,

    P(D>h) <= C min(1,r^2(r^2/h)^(2a))                    (T3)

for every `h>0`. This estimate concerns the entire remaining sum; bounding
only the second largest atom would not justify it.

The power in T3 is sharp up to structural constants. Choose two intervals
of length `r/8` separated by at least `r/2`, and require in each an atom
with size in `[U,2U]`, where `U=C_0 h/r^2` and `C_0` is fixed sufficiently
large. Their two-atom variance is

    [Q_1 Q_2/(Q_1+Q_2)](u_1-u_2)^2 >= U r^2/16 > h.

Adding more atoms cannot decrease the minimum weighted variance: for
every `c`, the enlarged quadratic sum dominates the two-atom sum.
The two Poisson counts are independent, each with mean comparable to
`r U^(-a)`. Hence

    P(D>h) >= c min(1,r^2(r^2/h)^(2a)).                    (T4)

The upper and lower constants need not agree. One broad future atom
alone has rank-one kinetic covariance and does not produce this Schur
noise; two time-separated contributions are required.

## T3. The clock-revealed regression coordinate

Let an independent common Gaussian observation noise have actual
covariance

    2b [[S_2,-S_1],[-S_1,S_0]] tensor I_d,    b>0.

Set `theta=S_1/S_0 in [0,r]`. If its components are `(N_x,N_v)`, the
regression residual

    N_x+theta N_v

is independent of `N_v` conditional on the clock and has covariance
`2bD I_d`. Thus the observed coordinate `y_x+theta y_v` equals the
latent intercept `X+theta V` plus this residual. The clock is revealed
to this classifier; no change to the original receiving law is made.

Combining T3 with an independent standard Gaussian `Z` yields

    P(|sqrt(2bD)Z|>delta)
       <= C min(1,b^(2a) r^(2+4a) delta^(-4a)).           (T5)

Indeed condition on `Z`, apply T3 at `h=delta^2/(2b|Z|^2)`, and use its
finite `4a` moment. T4 and a fixed positive-probability Gaussian annulus
also give the matching lower scale. Equivalently, layer cake gives

    E exp[-H/D] <= C min(1,r^2(r^2/H)^(2a)), H>0.         (T6)

This can be proved directly by integrating
`H u^(-2)exp(-H/u)P(D>u)du`; the resulting Gamma integral is finite.

## T4. Conditional overlap before clock averaging

At a fixed source and fixed future clock, let two finite latent measures
of masses `M_0,M_1` have spatial supports at distance at least `delta`
and velocity supports in `|v|<=V`. If `2rV<=delta/2`, their latent
intercepts are at distance at least `delta/2`. A nearest-support
classifier therefore has each colour's error bounded by its mass times
`C_d exp[-c_d delta^2/(bD)]`.

For their observed densities `n_i`, split the Hellinger integral over
the two classifier regions and apply Cauchy--Schwarz on each region.
This proves, on the fixed clock fibre,

    int sqrt(n_0 n_1)
      <= C_d sqrt(M_0 M_1) exp[-c_d delta^2/(bD)].        (T7)

The constants absorb the halving of the Gaussian exponent. Averaging
T7 using T6 gives the same two-contribution power
`b^(2a) r^(2+4a) delta^(-4a)`. Taking a square root after averaging a
stable-tail error instead would lose half this power and is unnecessary.
The support and mass hypotheses must be valid on each actual conditional
fibre on which this estimate is applied.

There is also a pairwise form that does not require globally separated
supports. Let `pi_i(dz_i|y)` be the two Gaussian posteriors and define

    dPi=e(y)dy pi_0(dz_0|y)pi_1(dz_1|y),
    e=sqrt(n_0n_1).

Restrict to pairs with both `|v_i|<=V` and `|x_0-x_1|>delta`, again
assuming `2rV<=delta/2`. At least one of their two Gaussian intercept
residuals has length greater than `delta/4`. For either colour, the
`Pi` mass of that event is bounded by

    sqrt[(int n_i pi_i(event)dy)(int n_(1-i)pi_i(event)dy)]
       <= sqrt(M_0M_1) [C_d exp(-c_d delta^2/(bD))]^(1/2).

Consequently T7, with changed constants, bounds the mass of these far
spatial pairs. The other posterior-pair events retain their actual
positive masses; no unbounded-velocity tail is discarded.

## T5. Scope and the complete-current extension

This note handles the strict future covariance. The actual completed
current also contains a remaining variance `q`, whose Schur complement
is `D_q=S_2-S_1^2/(S_0+q)`. The exact original Palm weight is then
proportional to `b^(-1)q^(-a)/(q+c_0)dq`, with
`c_0=S_0-S_1^2/S_2`. Its stronger weighted estimate is proved separately
in `mollification_mirror_schur_two_mark_geometry.md` (MSG34).

The present bound supplies the two-strict-future part of that estimate
and an independent short proof of its trimmed-tail input. It does not
pay a one-future-plus-current event, establish bounded native velocity,
identify an arithmetic-bridge history with its incoming trace, or prove
the target Hölder theorem. Those remain actual-carrier/source questions.
