# A real-line lift of the nonkinetic singular-occupation construction

Date: 2026-11-03. Author: `/root/communication`.
Status: complete auxiliary candidate; independent audit requested.
Abbreviation: RLO. This is a scope correction for a generic projected
Krylov route, not a counterexample to the original classical kinetic
Holder problem.

The inherited circle construction is reconstructed in full in
`../2026-10-28/AUDIT.md`, blob
`f86094a120c644f80c6bcbe84bd4f91f9aacf408`, Section 6. That audit explicitly
excluded an exploratory real-line lift. The argument below supplies a
real-line path construction, retaining the finite marked reset jointly
through the limit. It then embeds the projected obstruction into actual
kinetic laws on any buffered interval of a fixed outgoing shear clock.

## RLO1. Exact assertion and inherited finite-shell input

Fix `0<sigma<2` and `0<lambda<Lambda`, and let
`nu(dw)=|w|^(-1-sigma)dw`. There exist one Borel, periodic, increment-even
row `khat(v,w)` in `[lambda,Lambda]`, two real-valued actual cadlag
martingale laws for

    L_khat phi(v) = (1/2) integral delta_w^2 phi(v) khat(v,w) nu(dw),

and disjoint periodic Lebesgue-null Borel sets `B_0,B_1` such that both
laws start from uniform probability on `[0,2pi)`, while

    E_i integral_0^T 1_{B_i^c}(V_t) dt = 0
    for every finite T.                                      (RLO1)

Velocity has no continuous martingale part and has zero drift under
symmetric truncation. The assertion is about actual martingale laws;
neither uniqueness nor a common prescribed Markov selection is assumed.

Here is the precise inherited input. Put `P=2pi`,
`a_*=(lambda+Lambda)/2`, `e_*=(Lambda-lambda)/2`. The frequencies may be
chosen sufficiently large and lacunary so that the disjoint-shell rows

    k_N(v,w)=a_*+e_* sum_(j<=N)
          1_{1/n_j<=|w|<2/n_j} cos(n_j v)                    (RLO2)

have smooth invariant circle probabilities `mu_N`, converging weakly to
a circle probability `mu` carried by a Haar-null Borel set `A`.
The rows have a pointwise infinite-shell limit `k_infty`. For every
bounded C2 real test phi,

    ||(L_infty-L_N)phi||_infinity
       <= C ||phi''||_infinity sum_(j>N) n_j^(sigma-2) -> 0.   (RLO3)

The same estimate holds for C2 tests on the circle. The two-scale
invariant-law construction and the singularity of mu are proved in the
inherited audit; they are inputs here, rather than reasserted as a new
Fourier construction. Choose all small shells below P. Reserve the even
real increment channel

    J(w)=j_0 1_{P<|w|<2P},
    0<j_0<=lambda/[2(2P)^(1+sigma)],
    q=integral J(w)dw=2P j_0.                                (RLO4)

It lies below half the original lower row. Modulo P its operator is
exactly `q(H-I)`, with H circle Haar probability.

## RLO2. Construct on the line before taking a limit

For each finite N, construct the REAL process with row k_N. Outside the
finite union of shells the row is the constant a_*. On that union,
finite-rate proposals with the smooth acceptance probabilities realize
k_N. The remaining additive small-jump process and the independent
channel J give a direct cadlag construction. Equivalently one may use
the finite-shell Feller construction, now on the line; no quotient lift
of an already constructed circle path is being assumed.

At every J event, flip a flag in `{0,1}`. Start V from representatives of
mu_N in `[0,P)` and the flag from an independent fair bit. The projection
of the joint process modulo P has one-time law `mu_N` times a fair bit:
the velocity projection has the original circle generator and invariant
initial law; the independent initial fair flag remains fair after any
number of flips. The real velocity itself need not be stationary.

Uniform stable upper bounds and evenness give, at every bounded stopping
time tau, the conditional maximal estimate

    P(sup_(u<=h) |V_(tau+u)-V_tau|>r | F_tau)
           <= C h r^(-sigma).                               (RLO5)

For completeness, exclude a jump larger than r/2 using its upper rate,
and apply the square-martingale maximal inequality to the remaining
symmetrically compensated jumps. Their bracket rate is at most
`C r^(2-sigma)`. Annular drift vanishes by evenness. This argument needs
no first moment of the large jumps.

Initial representatives lie in a fixed compact set. RLO5 gives compact
containment on each finite time horizon and Aldous tightness. The flag
has constant finite flip rate q. Thus the real joint paths are tight in
the cadlag path space, and a diagonal subsequence gives a law on the
entire half-line.

For a test `Phi(v,e)` smooth and compactly supported in v for each flag
value e, the joint generator is

    A_N Phi(v,e)
      = integral [Phi(v+w,e)-Phi(v,e)-the symmetric small-jump linear term]
                       [k_N(v,w)nu(dw)-J(w)dw]
        + integral J(w)[Phi(v+w,1-e)-Phi(v,e)]dw.              (RLO6)

Each A_N Phi is bounded and continuous. RLO3 applies componentwise and
shows uniform convergence to a bounded CONTINUOUS A_infty Phi. The
uniform limit is continuous even though no uniform coefficient modulus
in v is asserted. Standard bounded-test martingale passage now applies:
path convergence gives convergence of time integrals of the continuous
bounded limiting generator; the uniform difference tends to zero.
Use deterministic continuity times first and then the cadlag martingale
version. Hence the limiting joint law solves A_infty.

This passage identifies the actual real jump characteristics. Its
velocity row is k_infty nu, with zero symmetric-truncation drift and no
continuous martingale covariance. One can also exclude an extra
continuous covariance directly from the uniform bound
`integral_(|w|<=r) w^2 k_N nu <= C r^(2-sigma) -> 0`.
The flag-changing jump channel retains the marked compensator
`J(w)dw dt`; it is identified in the JOINT generator RLO6. A quotient
process with unrecorded winding increments would not suffice for this
step.

Modulo P, the limiting one-time law is mu at every deterministic time.
This follows either from the joint finite-dimensional convergence at
continuity times, or by passing the constant finite-N circle marginals
and then using stochastic continuity. Therefore, for
`B=A+P Z`,

    integral_0^T 1_{B^c}(V_t)dt=0 almost surely             (RLO7)

for every finite T, by Fubini and a countable exhaustion.

## RLO3. The real initial source after the marked reset

Let S be the first flag change. Its constant hazard gives
`P(S>t)=exp(-qt)`, so S is finite almost surely and `ES=1/q`.
The true post-jump velocity is retained. Since J projects to the uniform
reset kernel, compensation at the first flip gives, for every bounded
periodic g,

    E g(V_S)
      = E integral_0^infinity 1_{S>=t}
                integral J(w)g(V_(t-)+w)dw dt
      = E integral_0^infinity 1_{S>=t}q H(g)dt
      = H(g).                                                (RLO8)

Set `M=floor(V_S/P)`, an integer measurable at S, and define

    W_t=V_(S+t)-P M.                                         (RLO9)

Then W_0 is uniform on `[0,P)` as a REAL variable. The periodic row is
unchanged by this random integer translation. More explicitly, on the
event `{M=m}` use the test `phi_m(v)=phi(v-Pm)` after S. Periodicity gives

    L_infty phi_m(v) = (L_infty phi)(v-Pm).

The generator bounds are uniform in m because the C2 and sup norms of
these translated tests are unchanged. Optional sampling, first for
bounded S and then using `ES<infinity` and bounded test generators,
therefore proves the martingale identities for W with the SAME original
periodic row k_infty. No Markov or strong Markov assertion is used.

The set B is periodic. Pathwise RLO7 holds on the entire half-line, hence
on the random intervals `[S,S+T]` as well. It follows that W starts from
compact uniform density and has zero time occupation outside B.
Its initial value lies outside B almost surely; this is compatible with
RLO7, which is an ordinary-time occupation assertion and does not change
the genuine time-zero source.

## RLO4. One common row and two disjoint carriers

Choose a circle translation theta with `mu_theta(A)=0`; almost every
theta has this property by Fubini because H(A)=0. Apply the preceding
real construction to the translated finite-shell rows and invariant
measures. It gives another law, again starting uniformly on `[0,P)`,
with row `k_infty(v-theta,w)` and time occupation carried by `A+theta+P Z`.

Take `B_0=A+P Z` and
`B_1=(A+theta+P Z)\B_0`. Both are periodic null Borel sets and the second
law gives B_0 zero time occupation. Define the ONE pointwise row

    khat(v,w)=k_infty(v,w)                 on B_0,
              k_infty(v-theta,w)         on B_0^c.           (RLO10)

It is Borel, even in w, periodic in v, and has the original bounds.
Each constructed law spends almost all ordinary time in its own carrier,
where the glued generator agrees with its previously constructed one.
All martingale generator integrals are therefore unchanged. This proves
RLO1. The order is construction with continuous test generators, then
gluing on EXACT occupation carriers. There is no weak passage through
the glued Borel generator.

In particular even a single such law disproves a universal estimate of
the form `E integral 1_E(V_t)dt <= C |E|^eta`, eta>0, for arbitrary
predictable stable-comparable even rows from this compact source with a
bounded Lebesgue density: choose a bounded piece of the null carrier with positive
occupation. A universal Lebesgue Lp occupation estimate is likewise
impossible in this scope.

## RLO5. Actual kinetic embedding of the projected obstruction

Fix a terminal clock T>0 and a buffered interval `0<=t<=T_0<T`. Put

    h(t)=T-t,       q(t)=integral_0^t h(s)^sigma ds.

Let Y_q have either real law from RLO1, with its common row khat. Set
V_0=0, X_0=Y_0, and on the buffered interval define

    dV_t=h(t)^(-1)dY_(q(t)),
    X_t=Y_(q(t))-h(t)V_t.                                  (RLO11)

The stochastic integral is legitimate since h is bounded away from zero
on this interval. The product rule gives `dX_t=V_t dt`, exactly. A Y
jump j becomes the velocity mark w=j/h. The deterministic clock and
mark Jacobian cancel:

    q'(t) |h(t)w|^(-1-sigma) h(t)
       = |w|^(-1-sigma).

Thus the actual kinetic row is the COMMON Borel state row

    k(t,x,v,w)=khat(x+h(t)v, h(t)w),                         (RLO12)

which retains lambda, Lambda and increment evenness. Symmetric changes
of truncation introduce no drift. The outgoing coordinate is exactly

    X_t+(T-t)V_t=Y_(q(t)).                                  (RLO13)

The clock has positive bounded derivative on the buffered interval, so
its projected time occupation is carried by the two disjoint null sets
B_i. Both kinetic laws have the same initial X source and V_0=0.
Therefore a generic one-law Lebesgue small-set/Krylov theorem for this
outgoing coordinate cannot follow merely from its actual predictable
stable row, even if one retains a common pointwise kinetic row.

This is NOT a singularity statement for actual X-time occupation. The
outgoing coordinate uses one fixed future T, and h is nonzero throughout
the asserted interval. Nor are the two laws equipped with a common
classical near-binary profile or the normalized opposite-anchor failure
package. Their identical initial source in fact precludes opposite
values of one such deterministic profile there. The target remains open;
the result only rules out the indicated generic projected-law shortcut.
