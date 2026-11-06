# A stopped posterior predictor pays repeated original velocity renewals

Date: 2026-10-26. Author: `/root/assignment_coupling`.
Status: auxiliary proof, self-checked; independent audit requested.
This applies the existing factorial genealogy to the new stopped-record
posterior. It gives stronger actual-law small-error and energy constraints,
not the missing spatial-overlap lower bound.

Sources: SPE `stopped_record_posterior_energy_20261026b.md`, frozen
42e8cdb0b4034dbeb510aa53923073a3a79aae5b; BPE
`backward_posterior_predictor_energy_20261026b.md`; FVG
`factorial_virtual_genealogy_color_budget_20261026b.md`, frozen
e7ac55a09674d58da7937fde3d382fe1270369c1; and FPE
`factorial_poisson_tail_envelope_20261026b.md`, frozen
65bb52e0de57f17d8d8c08f57a08011934144ae1. The binary predictor idea is
BPE's; the contribution here is its exact stopped-record/all-generation
implementation using the original uniform channel and zero source.

## PFG1. One absorbing law and a bounded backward martingale

Use SPE's actual SCI law stopped on velocity exit from B_R. Its state W_r
is the live kinetic phase, or its permanent actual exit record. This
record contains the prestate, poststate, exit time and original mark, but
not the binary initial label I. The common transition is Markov and
independent of I. Every virtual descendant uses this SAME absorbing rule,
the same absolute final clock T, and the same original live kernel.

Write eta_T(W_T)=E[I|W_T], R(T)=E eta_T^2, and

    D=E I-R(T)=E Var(I|W_T)<=delta.                     (PFG1.1)

The last inequality is SPE1's actual solution prediction bound, with no
exit-probability term. Fix the terminal observable phi=eta_T, with any
bounded Borel extension off its actual law, and set

    h_r(w)=S_(r,T)phi(w),
    F_r=I+(1-2I)h_r(W_r)=|I-h_r(W_r)|.                 (PFG1.2)

The explicit SCI strong Markov construction makes h_r(W_r) a bounded
martingale in the original causal filtration, also when I is included.
After absorption it is constant. Thus F is a [0,1]-valued martingale and

    E F_0=E F_T=2D.                                   (PFG1.3)

Indeed E phi=E I and E[I phi]=E eta_T^2=R(T). No classical backward PDE,
source bound, coefficient regularity, or phase-density bound is needed
for this martingale identity. BPE's positive-time continuous version is
available on its global phase law; the stopped argument below does not
assume an additional unproved continuity theorem at the exit-record seam.

## PFG2. The jump representative needed for the energy estimate

For precision, use the jointly Borel Markov potential h and the cadlag
conditional-expectation martingale M_r=E[phi(W_T)|F_r]. At deterministic
r the two agree almost surely: M_r=h_r(W_r). Fubini gives this equality
for dr times probability almost every (r,omega). Cadlag paths have only
countably many discontinuities, so replacing both state and martingale
by their left limits preserves that almost-everywhere equality:

    M_(r-)=h_r(W_(r-)).                                (PFG2.1)

Both sides are predictable: W_- is predictable and h is jointly Borel.
For each finite physical increment annulus, the jump compensator is
absolutely continuous in dr and has a bounded total rate on live states.
It follows from (PFG2.1) by compensation that the same equality holds at
all jumps of that annulus almost surely. Exhaust the annuli.

At each such jump time S<T, the explicit strong Markov property gives
M_S=h_S(W_S), by conditional expectation of the fixed terminal phi.
Consequently at every original interior jump,

    Delta M_S=h_S(Z_(S-)+(0,Delta V_S))-h_S(Z_(S-)).     (PFG2.2)

This uses the actual new record on an exiting jump; only interior jumps
are used for the lower-elliptic fiber estimate below. Nonjump exits or
other martingale variation can contribute additional nonnegative
quadratic variation, which need not be represented by that fiber form.
The argument avoids differentiating h or selecting receiving values by
an unstated uniform density bound. The same proof applies to every
fresh Markov child from its birth state.

## PFG3. Exact factorial birth-color payment

Choose H supported in a fixed compact subset of B_R and q>0 with

    q H(u)<=K_r(y,v,u-v),          v in B_R, u in supp H.

The original stable lower bound supplies q structurally for bounded H.
These marks stay live. Reserve the original qH channel as in FVG,
count its original marks before a common birth deadline T_b<T, and
create virtual children at rate gamma H before that deadline. Let m_n
be n-th born mass and c_n its first error |I-h_birth|.

FVG applies with zero source and deficit epsilon=2D. For 0<epsilon<1,
mu=qT_b, b_n=(gamma T_b)^n/n!, and FPE's exact envelope, it gives

    c_n <= b_n R_(mu,n)(epsilon).                     (PFG3.1)

There is no additive eT term. Explicitly, if

    epsilon=Q_mu(j+1)+alpha p_mu(j),  0<=alpha<=1,

then R_(mu,n)(epsilon)=Q_mu(j+1-n)+alpha p_mu(j-n), with the conventions
in FPE. A known upper bound 2delta may replace epsilon by monotonicity.
For D=0 every finite-generation error is zero directly.

The exact ordered-tag representation retains the original label I on
every descendant, but the physical kernel, H, and absorbing record do
not use I. No descendant is selected by a future favorable event. The
terminal observable phi is FIXED from the original prior throughout;
it is not recomputed separately for each new generation.

## PFG4. Each generation's original energy is paid with constant one

For a child born at (a,w,I), let its martingale F run to the common cap
T, including its absorbing exit value. Squared-martingale variation gives

    E sum_(a<S<=T) |Delta h_S(W_S)|^2
        <=E(F_T-F_a)^2
         =E F_T^2-F_a^2 <=F_a.                        (PFG4.1)

Compensate the interior jumps using PFG2 and integrate over n-th births:

    E_n int_(birth)^T 1_(live)
       int_(u in B_R) K_r(y,v,u-v)|h_r(y,u)-h_r(y,v)|^2 du dr
                                                  <=c_n. (PFG4.2)

Here E_n denotes integration over the finite expected born measure and
each child's fresh original continuation. It is not a probability
normalization. Similarly, positivity and the martingale property imply

    E_n int_(birth)^T 1_(live)|I-h_r(Z_r)| dr <=T c_n.  (PFG4.3)

Thus every controlled population has both first prediction error and
original interior dissipation paid by its exact birth budget. No
transfer of an unbounded Gamma variable by a likelihood estimate is
being asserted. The martingale square identity is applied anew to each
actual child law, then integrated.

## PFG5. The resulting projected-overlap constraint

Choose any final receiving interval J_t contained in [T_b,T]. Let
mu_n(dr,dy,dv,dI) be the finite live occupation measure of the n-th
population there, and let rho_(n,i) be its (r,y) projection with label i.
All live branches have the same function h_r(y,v).

Take a second probability density H_0 supported inside B_R with original
subordinate rate q_0>0. It is a virtual observation only; it need not
be physically applied to the path. PFG4 and the scalar square inequality
give

    int mu_n H_0(du)|I-h_r(y,u)|^2
               <=2T c_n+(2/q_0)c_n.                  (PFG5.1)

The mark remains in the live component. This restriction is essential:
an exiting observation could create a record containing the old source
velocity, so its post-observation predictor would not be a function of
the common (r,y,u) alone.

After this common observation the label posterior depends only on
(r,y), since H_0 is label-independent. Conditional expectation minimizes
squared error. Its Bayes variance is at least half of the maximal common
submeasure of rho_(n,0) and rho_(n,1). Consequently

    ||rho_(n,0) wedge rho_(n,1)||
                 <=4(T+q_0^(-1)) c_n
                 <=4(T+q_0^(-1)) b_n R_(mu,n)(2D).     (PFG5.2)

This is an upper bound on raw occupation measures. It includes neither
a survival normalization nor an exit-probability floor. A common retained
source record can be included in the base only if it is used identically
by both populations and by the Markov continuation.

In FVG's interior-box insertion geometry, each label's normalized birth,
final surviving, and reserved-interval occupation mass has a uniform
positive lower bound. The normalized overlap upper bound then tends
to zero even for n=j-k(delta), k(delta) tending to infinity. This sharply
states what a geometric mixing argument would have to contradict.

## Remaining obligation

PFG supplies the exact no-source, no-exit-floor bridge from a single
stopped posterior to many genuine original continuations. It does not
prove that the two projected occupation measures in PFG5 have any common
mass. Replacing actual time by a random final time still leaves that time
as part of the common observation. Erasing it can increase overlap while
discarding the predictor h_r; that information loss must be estimated
separately. No such estimate, general spatial mixing, or target Hölder
conclusion is asserted here.
