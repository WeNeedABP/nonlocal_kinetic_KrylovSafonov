# One actual Doob entropy budget for all bridges before a terminal time

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete auxiliary derivation; independent audit requested.
This pays all auxiliary terminal-weight currents by one chronological
entropy budget. DTE7 sharpens the cohort/whole relative drift cost to
O(1+log(1/h)) for DBP's independent flags. It does not identify the
intermediate populations with the physical discounted cohorts or
resolve the terminal spatial trace.

Inputs: SLC/OBC's actual full-clock conditional martingale, SDK/SDR/UMR's
endpoint-preserving Markov Stein bridges, and EWB's exact weak weighted
bridge flux. DBP's upper clock cutoff supplies global integrability;
without it the statements can first be localized to bounded total clock.

## DTE1. Fix the terminal time, actual law, clock, and terminal weight

Fix a physical terminal time t_*>0 and let U=S_(t_*). Condition on the
complete common-clock configuration through t_* as in SLC/OBC. Thus U
and all open bridge intervals `(a_j,b_j)` are deterministic under this
conditional law. Their union has full Lebesgue measure in [0,U].

Use the actual progressive filtration of OBC/UMR: original incoming
history is retained, the current independent flag is revealed at its
left edge, the current Stein bridge is revealed progressively, and the
remaining original endpoint/history data are revealed at its right edge.
Other original information may also be revealed on the clock range.
All these revelations are included; none is assumed absent.

Let F be a bounded nonnegative variable measurable with respect to the
ORIGINAL physical marked path and flags through t_*. It must not depend
on a newly chosen interior auxiliary Stein path. Initially suppose
`0<=F<=1`. Write

    B_u=E[F | progressive operational history through u],
    B_0=E[F | initial operational history].                (DTE1)

This is the actual bounded Doob martingale. The terminal original data
are all revealed, so B_U=F. Conditioning on the full clock does not
mean revealing every future flag or every future original endpoint.

At a fixed bridge, condition further on its incoming permitted history,
including its current flag. Let

    b_j(w)=E[F | that history, current endpoint w],
    m_j=integral b_j(w)P_j(dw).

UMR7 and the endpoint-disintegrated attachment identify B inside this
bridge with the progressive endpoint posterior. In normalized coordinates,

    B_(a_j+q_j u)=P_(j,-log u)b_j(Y_u/sqrt(u)),    0<u<1.  (DTE2)

Its left value after the flag revelation is m_j. Its right value BEFORE
any extra original-history revelation is b_j(w_j). A later revelation
can change the Doob martingale further. That possible change is retained
below as a nonnegative entropy increment, not silently set to zero.

## DTE2. Exact conditional bridge energy is an entropy increment

Let Phi(x)=x log x, Phi(0)=0. EWB gives an additional weak current J_j
for the F-weighted population through this bridge. In physical velocity
coordinates and operational length l, write its reference diffusion
matrix as C_j and its F-weighted measure as nu_j. Then

    E_j:=integral_(a_j)^(b_j) integral
                          J_j^T C_j^(-1)J_j/dnu_j
         =2 Ent_(P_j)(b_j)
         =2{E[Phi(b_j(w_j)) | incoming history]-Phi(m_j)}. (DTE3)

The quotient is the convex measure perspective, with the usual zero
convention. Both mass and current here are NONNORMALIZED. EWB's scaling
shows that no q_j, Q_j, or inverse acceptance probability multiplies
DTE3. Each displayed entropy increment is nonnegative.

For finite information sigma fields H_1 contained in H_2,

    E Phi(E[F|H_2])-E Phi(E[F|H_1]) >=0                  (DTE4)

by conditional Jensen. Thus flag revelations at left edges, extra
original data at right edges, and any other information revealed on the
clock range consume additional nonnegative entropy increments. Omitting
them from the sum of bridge energies can only decrease the total sum.

For any FINITE collection of disjoint bridge intervals, order those
intervals in operational time. Insert the intervening information sigma
fields and use DTE4. The bridge increments then satisfy

    sum_j E[E_j | complete clock]
       <=2 E[Phi(F)-Phi(B_0) | complete clock],            (DTE5)

where the sum may first be over that finite collection. This argument
does not require consecutive clock atoms or a chronological successor.
Both endpoints of every retained bridge are part of the accounting.

## DTE3. Infinite activity does not create a per-jump loss

Exhaust the countable set of actual bridge intervals by finite subsets.
All their energies are nonnegative. Monotone convergence in DTE5 gives

    E[sum_all bridges E_j | complete clock]
       <=2 E[Phi(F)-Phi(B_0) | complete clock].            (DTE6)

The right side is at most `2 Ent(F | complete clock)`, since the initial
operational history may contain more information than the clock alone.
After averaging over the clock,

    E sum_all bridges E_j <= 2 Ent_P(F) <= 2/euler.       (DTE7)

The first upper bound also follows directly from the tower property and
convexity of Phi at B_0. For the second, if m=E F then
`Ent_P(F)=E F log(F/m)<=m log(1/m)<=1/euler`.

This is a genuine chronology telescope. It does not sum a uniform
constant over infinitely many atoms. Nor does it bound the current by
the number of accepted births. The terminal information is the single
budget, and all unused revelation increments have the correct sign.

## DTE4. A global weak drift representation, with no hidden range source

For clarity work first in OBC's Galilean phase coordinates

    Z_u=(Xhat_u-tau(u)M_u, M_u),
    dZ_u=L_(tau(u))dM_u,       L_t=(-t I,I)^T.

Under the full-clock conditional law, Z is a continuous martingale with
quadratic covariance absolutely continuous in du. B is a bounded Doob
martingale. Their cross variation is absolutely continuous in du by
the Kunita--Watanabe inequality: a du-null set has zero Z quadratic
variation and therefore zero cross variation. Consequently the product
formula for `B_u phi(Z_u)` has no singular drift on the clock range.

Within every open bridge, EWB identifies its weak drift current exactly
as `L_(tau) J_j`. These intervals cover du-almost every time. The global
product formula therefore pastes their weak equations without an
additional unaccounted range-supported source. At an extra information
revelation the state is continuous, and conditional expectation gives

    E[B_after phi(Z)] = E[B_before phi(Z)].                (DTE8)

Hence those revelations may change the latent Doob variable and consume
entropy, but they do not create an endpoint source in the WEIGHTED STATE
MEASURE. This is different from the explicit physical birth population.

More precisely the terminal-weighted family

    rho_u^F = E[F delta_(Z_u)] = E[B_u delta_(Z_u)]

has the weak equation

    partial_u rho^F
       =(1/2)D_Z^2 : E[B_u L_tau C_u L_tau^T delta_(Z_u)]
                            -div_Z K^F,                 (DTE9)

where K^F is the mixture of the currents `L_tau J_j`. The equation is
read conditional on the clock. One can keep the incoming-history index
throughout; after mixing, the convex matrix perspective bounds the
energy of the summed velocity current by DTE6. No phase-density premise
is needed: Radon--Nikodym densities are taken against the finite weighted
occupation measure, and matrix ellipticity defines the perspective.

In the original operational coordinates `(Xhat,M)`, the same equation
retains `-div_x(v rho^F) d tau`, diffusion in v times du, and the
additional velocity current times du. There is no physical birth/death
term for this Doob-weighted family. Its weights are martingales, not
the exponentially decaying cohort weights at intermediate physical times.

On DBP's truncated clock, E U<infinity. Since F<=1, C is uniformly bounded,
and DTE7 is finite, Cauchy--Schwarz makes the total additional current
integrable after averaging over the clock. This justifies the global
weak representation by finite-interval localization and passage to the
limit. Without the clock cutoff, the same statements hold conditional
on each finite clock or localized to bounded total clock; a global first
moment is not asserted merely from pathwise finite total clock.

## DTE5. Two terminal populations and a relative logarithmic drift bound

Apply the construction to TWO original terminal weights F,G satisfying

    0<=F<=1,       1<=G<=2,       F<=G.

Let their Doob projections be B^F,B^G and define, for fixed h>0,

    n_u=(1/h)E[B_u^F delta_(Z_u)],
    m_u=E[B_u^G delta_(Z_u)].                            (DTE10)

Then `n_u<=m_u/h` at every operational time. Let K_n,K_m be their
additional velocity currents, with the spatial Galilean factor retained
in the phase equation. EWB and DTE7 extend to G by homogeneity; G may
first be divided by two. Uniform ellipticity and the mixture perspective
give

    integral |K_n|^2/n <=(C/h) Ent(F),
    integral |K_m|^2/m <=C Ent(G).                        (DTE11)

These integrals include all current bridge intervals and expectation
over the clock; the constants are structural. In particular
`Ent(G)<=log 2`, while `Ent(F)<=1/euler`.

Writing r=n/m, the relative additional current is `K_rel=K_n-r K_m`.
Its energy is bounded by

    integral |K_rel|^2/n
       <=2 integral |K_n|^2/n
                  +2 integral r |K_m|^2/m
       <= (C/h)[Ent(F)+Ent(G)] <=C/h.                   (DTE12)

Any common positive Gaussian observation preserves the cap and these
current-energy bounds by conditional Jensen. Thus its contribution to
a logarithmic relative-entropy identity obeys

    |integral K_rel,obs.grad_v log r_obs|
       <=epsilon integral n_obs |grad_v log r_obs|^2
                                                  +C_epsilon/h. (DTE13)

The Fisher term must actually be available with the required sign in
the full argument. DTE13 does not change the positive anti-heat Fisher
sign in ICE12 or create a free dissipative term.

For a recent terminal cohort, one may sometimes improve the first term:
if E F<=C_0 h, then
`Ent(F)/h<=C[1+log(1/h)]` for small h. The old G contribution in DTE12
still has the displayed inverse-age scale. No improvement of that term
is asserted solely from the bound 1<=G<=2.

## DTE6. Exact application to the discounted cohort, and its limitation

At this FIXED terminal physical time t_*, choose

    F=h Z_h(t_*),       G=2-W_(t_*).

DBP/DGC's pathwise birth-weight sum gives `0<=F<=1-W_(t_*)<=G`.
The terminal measures in DTE10 are then exactly the actual
`n_h(t_*)` and `mu_(t_*)`, up to the deterministic Galilean coordinate
change. The same actual path and every endpoint are retained. The
finite source rate gives E F<=C h, so the improvement just noted applies
to the recent-population Doob current itself.

For an earlier physical time s, however,

    (1/h)E[E[h Z_h(t_*) | history through s] delta_(Z_s)]

is generally NOT `E[Z_h(s)delta_(Z_s)]`. Future accepted births and the
future discount are already represented in the former conditional
expectation. Accordingly its intermediate equation has NO DGC death
or birth term. Substituting the DLG physical source/death balance into
DTE9 would be incorrect.

One can construct this family separately for every terminal t_* and
integrate the uniform bounds over t_*. The resulting rectangle still
requires an explicit conversion of its terminal edge to the physical
discounted-cohort current, together with the actual Gaussian covariance
and incoming-history terms. DTE proves the finite relative-entropy
drift representation and removes a per-jump interpolation loss. It
does not pay that remaining terminal-edge conversion or the exact
target's spatial trace. The following sharper result uses the particular
independent-flag structure of DBP and does not change this limitation.

## DTE7. Exact two-weight perspective telescope and the DBP cancellation

There is a sharper conditional-history calculation. Let terminal weights
A,B satisfy `1<=A<=2` and `0<=B<=A/h`, and write A_u,B_u for their
progressive Doob projections. The convex perspective

    Phi(A,B)=B log(B/A)

has nonnegative expected increments under every information revelation.
At one bridge let h_A,h_B be the two endpoint posterior functions from
the SAME reversible Stein semigroup. For positive regularizations,
the common Dirichlet-form chain rule gives

    -d/ds integral p (P_s b_B) log[(P_s b_B)/(P_s b_A)]
       =(1/2) integral p (P_s b_B)
                  |grad log[(P_s b_B)/(P_s b_A)]|_tau^2.  (DTE14)

This follows by differentiating both arguments, using the symmetric
Dirichlet form in each term, and expanding the two gradients; the square
on the right is the resulting exact expression. Approximation by
b_B+epsilon and the positive lower bound on b_A justify the limit.
Changing from stationary s to bridge fraction and physical velocity
as in EWB identifies the left-to-right conditional perspective increase
as one half the relative drift energy

    integral nu_B |beta_B-beta_A|_(C^(-1))^2.             (DTE15)

Here beta_A=C grad log h_A and beta_B=C grad log h_B are conditional-
history drift fields and nu_B is the B-weighted bridge population.

The same finite-subset and monotone-convergence argument as DTE2--3
therefore gives, BEFORE mixing incoming histories,

    expected sum of DTE15
       <=2{E[B log(B/A)]-E[B_0 log(B_0/A_0)]}
       <=2 H_path,

    H_path=E[B log(B/A)]-N log(N/M),
    N=E B,       M=E A.                                  (DTE16)

The last inequality is Jensen for the perspective. It remains valid
after full-clock conditioning and averaging: initial-clock and other
revelations are nonnegative omitted increments. The terminal cap gives

    H_path<=N log(M/(hN)).                               (DTE17)

For general A one MUST distinguish this conditional energy from the
relative current after forgetting the incoming history. If m_j,n_j
are the conditional populations, their projected relative drift is

    K_n-r K_m
      =integral n_j(beta_B,j-beta_A,j)
          +[integral n_j beta_A,j-r integral m_j beta_A,j]. (DTE18)

The bracketed old-drift posterior term is not controlled by DTE16 alone.
The separate-energy bound DTE12 remains valid without extra structure.

DBP supplies precisely the needed extra structure for

    A=2-W_(t_*),       B=Z_h(t_*).

Conditional on the complete q-clock, W_(t_*) depends ONLY on the
independent flags of the finitely many clock atoms with q in I_A.
These flags are independent of the ENTIRE original marked physical
path, and the auxiliary bridge attachment is also independent of them
given that path and clock. During an open bridge the current flag has
already been revealed; every remaining relevant future flag is still
independent of the current endpoint and bridge. Consequently

    b_A,j(w)=E[A | incoming history, current flag]
                  is constant in w,
    grad h_A,j=0,       beta_A,j=0,       K_m=0.           (DTE19)

The old terminal Doob weight can change at flag revelations, including
a revealed non-A outcome, but those changes have the nonnegative
perspective accounting already included in DTE16. They create no
weighted-state source by DTE8. Equivalently, conditional on the full
q-clock, the old terminal weight is independent of the entire auxiliary
state path, so its weighted state family is a constant multiple of the
unweighted state family.

Thus the bracket in DTE18 vanishes EXACTLY in this construction. The
mixture perspective, uniform ellipticity and DTE16 imply

    integral |K_n-r K_m|^2/n
        =integral |K_n|^2/n
        <=C H_path<=C N log(M/(hN)).                      (DTE20)

The finite A base-channel rate bounds N=E Z_h(t_*) uniformly in h and
t_*. Since M<=2, the last expression is O(1+log(1/h)) for small h;
the value is zero when N=0. Common positive Gaussian observations
preserve DTE20. The logarithmic entropy pairing therefore costs only

    epsilon Fisher_v+C_epsilon[1+log(1/h)]               (DTE21)

for this entire collection of terminal-weight interpolation currents.
There is no per-jump or per-fraction summation loss.

DTE19 is specific to counting ALL A-flagged atoms in a fixed common-q
band. If W instead counts endpoint-accepted physical increments, or
if the original dynamics depend on the added flags, the independence
argument is unavailable and the bracket in DTE18 must be restored.
Neither DTE20 nor DTE21 controls the centered-increment/posterior term
of ICE, the anti-heat Fisher sign, or conversion from this fixed-terminal
Doob family to DLG's physical discounted-cohort balance.
