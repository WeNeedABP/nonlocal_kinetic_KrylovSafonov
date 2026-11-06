# Strong time compactness of the current native color

Date: 2026-11-06. Author: `/root/native_overlap`. Abbreviation: NTC.

Status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This gives strong L1-in-time compactness of the current binary color on
the actual common-profile scheme. Thus rapid time oscillation cannot
produce a mixed color Young limit in this construction. It does not
prove that the current color equals its initial value; genuine changes
of the limiting binary color remain possible.

## 1. Existing sharp temporal input and precise new use

The load-bearing sharp modulus is STE, not a new temporal regularity
claim for the target equation:

- `../../../sharp_temporal_extension_of_same_time_profiles_20261027a.md`,
  blob `a1de247bcedcfc1a67087f94cacc7252ab3a76b2`, especially STE1 and STE5.
- Its full independent reconstruction,
  `../../../sharp_temporal_extension_direct_audit_20261027a.md`,
  blob `7076955408faf1a59d95f86772bee6f2cbd0d5cf`.

Both exact files were read and materialized with their Git blob hashes
verified. STE is conditional on the same STF sharp failure profile
already used by NCI/FLR. Its coefficient is `1+C alpha`, with an additive
`o(alpha)` receiving-compact approximation error retained separately.
This note is a direct two-time-record consequence of that established
modulus, now applied to the time-varying color of NUP's actual law.

The native law input is NUP,
`native_overlap_union_profile_energy_ledger.md`,
blob `41c531a50b51b66026e944c381dbc97957c41284`, Sections 5--6. Its retained
receiving curvature and color energy pay its own receiver decoder.
NSE, `../../2026-11-04-window/core_native_brownian_center_envelope_law.md`
(`15ac751466206b6d6582058b09d1e3eaa28de537`), supplies the actual selected
construction and displacement-action argument. No estimate is imported
from a different occupation law.

Fix a horizon T, a compact source/center localization, and a finite
height cutoff H, before the native index. Stop and freeze the spatial
path at the prescribed first exit, and freeze its color at the last
valid selected color. All statements initially concern these stopped
objects. The usual vanishing mesh overshoots are included in a fixed
larger source compact.

## 2. An abstract decoder criterion

The elementary result used below has the following hypotheses. Let
`alpha_n->0`, and on one probability space for each n let

- `X_n:[0,T]->R^d` be an absolutely continuous path;
- `I_n:[0,T]->{0,1}` be measurable, frozen after a stopping time tau_n;
- `m_n(t,x) in [0,1]` be a deterministic receiver decoder on a fixed
  compact containing all the alive path positions;
- the stopped paths have

      E int_0^T |X_n'(t)|^2dt <= B;                    (NTC1)

- the actual decoder error before stopping satisfy

      E int_0^(tau_n) |I_n(t)-m_n(t,X_n(t))|dt
                                      <=A alpha_n;     (NTC2)

- with `p=1+sigma`, for `ell=|t-s|+|x-y|<=1` in that compact,

      |m_n(t,x)-m_n(s,y)|
         <=(1+C alpha_n)ell^(alpha_n/p)+epsilon_n,
      epsilon_n/alpha_n ->0.                          (NTC3)

Finite initial exceptions and uniformly bounded small additive errors
in NTC2 can be absorbed into A. The source data determine A,B,C, but
they are independent of n.

Then, for all sufficiently large n and `0<h<=min(T,1/4)`,

    E int_0^(T-h)|I_n(t+h)-I_n(t)|dt
      <= C_0 alpha_n/[1-h^(alpha_n/(2p))]+C_1 h.         (NTC4)

The constants depend only on A,B,C,T and the stated compact. In
particular

    limsup_n E int_0^(T-h)|I_n(t+h)-I_n(t)|dt
         <= 2p C_0/log(1/h)+C_1 h.                    (NTC5)

The estimate applies in every dimension. It does not require a density
for the phase law or conditional center law.

## 3. Proof of the two-time estimate

Write `e_n(t)=|I_n(t)-m_n(t,X_n(t))|` while the path is alive.
For two alive times t and `t+h` at which their binary colors differ,

    1 <= e_n(t)+e_n(t+h)
              +|m_n(t+h,X_n(t+h))-m_n(t,X_n(t))|.

Put `ell_n(t,h)=h+|X_n(t+h)-X_n(t)|`. On the part where `ell_n<=r<=1`,
NTC3 gives

    [1-r^(alpha_n/p)]/alpha_n
       <=[e_n(t)+e_n(t+h)]/alpha_n
                    +C+epsilon_n/alpha_n.             (NTC6)

Integrate only over the opposite-color, alive, `ell_n<=r` records and
take expectation. The two error integrals together are at most
`2A alpha_n`; the total record mass is at most T. Thus the mass of
these records is at most

    [2A+(C+epsilon_n/alpha_n)T]
               alpha_n/[1-r^(alpha_n/p)].              (NTC7)

This is the same fixed-mass logarithmic mechanism as STE5/LNM, and
retains its record-mass hypothesis. The colors need not have been
fixed at time zero; the binary opposite-color inequality is all that
was used.

The displacement action pays the discarded records. Cauchy--Schwarz
and Fubini give

    E int_0^(T-h)|X_n(t+h)-X_n(t)|^2dt
       <= h E int_0^(T-h)int_t^(t+h)|X_n'(s)|^2dsdt
       <=B h^2.                                       (NTC8)

Choose `r=sqrt(h)`. Since `h<=1/4`, `r-h>=r/2`, and therefore

    E |{t in [0,T-h]: ell_n(t,h)>sqrt(h)}|
       <=4B h.                                        (NTC9)

Pairs which straddle the stopping time have total time length at most
h on each path. If both times are after stopping the frozen colors
agree. Adding this h contribution to NTC7--9 proves NTC4. Finally

    alpha/[1-h^(alpha/(2p))] -> 2p/log(1/h)

for every fixed h, proving NTC5. The same bound is uniform over
`0<h<=delta`: its first term is at most its value at delta, while the
second is at most `C_1 delta`.

## 4. Strong L1 tightness, not merely a weak occupation limit

The uniform small-translation conclusion is

    lim_(delta->0) limsup_n sup_(0<h<=delta)
       E int_0^(T-h)|I_n(t+h)-I_n(t)|dt = 0.             (NTC10)

Together with `0<=I_n<=1`, this makes their probability laws tight in
`L1(0,T)`. One direct compactness proof uses block averages. For a fixed
block length delta, the block-average approximation takes values in a
finite-dimensional cube `[0,1]^N`. Its expected L1 error is bounded by
a constant times the mean of the translation errors for shifts up to
delta, plus a vanishing endpoint term. NTC10 makes this approximation
uniformly accurate along the tail of the sequence. Choosing successive
block lengths with summable Markov error probabilities gives, with
arbitrarily high probability, a totally bounded set in L1. Its closure
is compact. Each finite initial part of the sequence is tight separately.

Thus, jointly with the retained continuous position and center paths
and velocity occupation measures, one can extract an L1-valued color
limit. On a joint realization with strong L1 convergence,

    int_0^T dist(I(t),{0,1})dt
       <=int_0^T |I(t)-I_n(t)|dt ->0.

The limit I is therefore binary almost everywhere in time. In
particular the limiting color occupation cannot become a nontrivial
mixture merely through rapidly alternating finite-index colors.

This also preserves purity of a retained velocity occupation's color
coordinate. At the mesh level its color equals I_n(t). If I_n converges
strongly in L1, multiplying any bounded occupation test by `I_n-I`
costs at most its supremum norm times `||I_n-I||_1`. To pass a test
containing the possibly only measurable I(t), approximate I by
continuous functions in L1(dt); every velocity occupation has the same
dt marginal. Hence the limiting joint occupation has color I(t) almost
everywhere, even if its velocity component is relaxed.

No evaluation of I at every deterministic time is needed. If adaptedness
is required, retain its past restrictions in the L1 path space and pass
Brownian martingale identities against past-cylinder tests as in NSE.
Backward time averages give the appropriate measurable dt-version.
No future color history is added to a selector's information.

## 5. Verification for the actual NUP fields and meshes

Choose one fixed absolute receiving ball `B_S` and define

    m_j(t,x)=fint_(B_S) clip_[0,1] W_j(t,x,u)du.          (NTC11)

The reflected sharp profile has STE's `1+C alpha_j` spacetime bound.
At the same receiving velocity u, with u in this fixed ball, the
symmetric kinetic gauge is at most
`C_S(|t-s|+|x-y|)^(1/p)` when that last distance is at most one.
The fixed factor raised to alpha is `1+O(alpha)`. Clipping and averaging
are nonexpansive. NCI's locally uniform native approximation, chosen
with receiving-compact error `o(alpha_j)`, therefore gives exactly
NTC3, including its additive error. The source is homogeneous at the
limiting sharp profile; no unproved temporal modulus is assigned
directly to a general classical solution.

At each alive mesh point below H, NUP8 makes the selected winner
`O_H(alpha_j)`-close in W value to its current zero/one color. NUP15--16
and the actual receiving/source ledger imply

    E sum_alive h_k |I_k-m_j(t_k,X_k)| <=C_H alpha_j.

This pays NTC2 on the actual selected scheme. At each fixed classical
field, choose the mesh sufficiently fine that the change of the
receiver decoder along each physical flight has total integrated
error `o(alpha_j)`. Uniform continuity on the fixed classical
source/receiver compact permits this choice. It is made after that
field, exactly as for the source Taylor remainders; it is not a uniform
derivative assertion. Freeze the path/color at the stopped endpoint
as in Section 1. The mesh order thus yields NTC2 for the piecewise
constant selected color and the actual interpolated spatial path.

Finally the actual flight velocities satisfy
`b|v-C|^2<=D`. NUP/NSE's expected height estimate and the Brownian
center moment bound give NTC1, independently of the mesh and native
index. All constants are allowed to depend on the fixed H and source
compact. This verifies every premise of the abstract criterion.

Height and source localization can subsequently be enlarged using
their actual exit-probability bounds. One must retain their order:
first prove the compact stopped statement, then make the probability
of stopping small. No estimate uniform in H through NCL's exponential
separation constant is asserted or needed here.

## 6. What changes at the frontier

The warning in NUP Section 7 about arbitrary weak time averaging is
correct as a generic statement, but this specific native construction
has the additional sharp temporal decoder input. NTC uses it to obtain
strong L1 color compactness. NCS's predictable fresh-center classifiers,
whenever compared to these actual selected colors with vanishing L1
error, inherit the same compactness and the same binary limit.

This improvement does **not** show that the binary limit is constant
in time. A single jump of color already has translation error of order
h and satisfies NTC5. More general measurable binary changes are not
excluded by the logarithmic modulus. Thus no conclusion of equality
with the original initial color, no paid singular switch trace, and no
common spatial component has been proved.

The next obligation is sharper: control actual changes of this now
strongly retained binary current color, using the original receiver
source and the center/flight selection work. Rapid time mixing is no
longer a necessary additional uncertainty in that question.
