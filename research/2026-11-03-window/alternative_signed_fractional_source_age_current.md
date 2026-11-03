# A signed fractional-information defect from a genuine heavy source

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete auxiliary fixed-copy expansion; independent audit
requested. This is a signed refinement of CST for a particular genuine
finite source. It does not give an absolute upper bound on the original
spatial current, and it does not identify a nonlinear posterior-age
population with a linear source age.

## SFE1. Original law and an admissible source at every order

Use the existing conservative original kinetic law of CST: `X'=V`,
cadlag pure-jump V, no continuous velocity martingale, zero symmetric-
truncation drift, and predictable increment-even row

    lambda |z|^(-d-sigma)<=K_t(z)<=Lambda |z|^(-d-sigma),
    0<sigma<2.

The row may depend on the actual entire past. Let `I in {0,1}` be an
initial-measurable immutable label. Bounded initial velocity is assumed
only to realize the full signed currents through weighted LVM below;
the weak observed expansion itself does not need an initial moment.

Choose once and for all

    max(1,sigma)<gamma<min(2,1+sigma).                 (SFE1)

This is possible for every sigma in (0,2); `gamma=1+sigma/2` is one
choice. Define the EVEN probability density

    Gamma_gamma(z)=c_gamma(1+|z|^2)^(-(d+gamma)/2),
    c_gamma=Gamma_Euler((d+gamma)/2)
                       /[pi^(d/2) Gamma_Euler(gamma/2)].      (SFE2)

Here and below Gamma_Euler denotes the gamma function, to distinguish it
from the source density. Since gamma>sigma,

    C_source:=sup_(z!=0) |z|^(d+sigma) Gamma_gamma(z)<infinity.

Choose a fixed `lambda_0>0` with `lambda_0 C_source<=lambda/4`.
The density `lambda_0 Gamma_gamma` is therefore a genuine finite channel
inside the unchanged original row. Designate its actual marked jumps,
with compensator `lambda_0 dt Gamma_gamma(z)dz`; do not force a new jump
or replace a future. The remaining row still has a structural lower
floor. The designation can be made by the usual independent marking of
the already existing jump measure.

The source has unbounded marks and infinite second moment, but it has
every moment of order less than gamma, including a finite first moment.
Its mean is zero. The count N_source has deterministic compensator
lambda_0 dt and the usual Poisson count moments. Its source times need
not be independent of the full future trajectory.

Use the seeded LINEAR age

    T_eta(t)=lambda_0 exp(-t/eta)
                 +eta^(-1) sum_(source s<=t) exp[-(t-s)/eta]. (SFE3)

Its mean is lambda_0 and its initial value is exactly lambda_0. Write
`mu_t^i=E[1_(I=i) delta_(X_t)]` and
`n_(eta,t)^i=E[T_eta(t)1_(I=i)delta_(X_t)]`.

## SFE2. Keep the source convolution exact

Let g be a probability density in W^(2,1), with spatial scale ell.
CST's focal process `Y_r^t=X_r+(t-r)V_r` has jump `(t-r)z` and no
transport differential. Its conditional bounded-test Dynkin estimate is

    ||Law(X_t|actual history at s)*g_ell
                -g_ell(.-X_s-(t-s)V_s)||_1
                   <=C(t-s)^(1+sigma)ell^(-sigma).           (SFE4)

This estimate is uniform in the starting velocity. In particular it
holds after an unbounded genuine source mark, since its constant does
not depend on that mark or on the incoming velocity.

Let `u=t-s`, and let Gamma_(gamma,u) be the law of uZ for
`Z~Gamma_gamma`. Disintegrate the ACTUAL source measure by source time,
PREhistory and mark. Predictable compensation gives lambda_0 ds times
the original PREhistory law and the fixed mark law Gamma_gamma. The
actual postsource future is within the SFE4 error of
`X_s+uV_s+uZ`. The ordinary original future with that same PREhistory,
subsequently convolved by Gamma_(gamma,u), is within the same error of
the same ballistic expression. Convolution contracts L1. Thus the true
source cohort nu_(s,t) satisfies

    sum_i ||nu_(s,t)^i*g_ell
                   -mu_t^i*Gamma_(gamma,u)*g_ell||_1
                   <=C u^(1+sigma)ell^(-sigma).               (SFE5)

Both comparisons retain exactly the SAME immutable I in their common
PREhistory. The actual source future is not refitted or assigned the
ordinary law. SFE5 uses two separate focal estimates and an exact
ballistic convolution; it does not assert a coupling of future strong
solutions with changed initial velocities.

The seed and all source lags have total mass lambda_0. Averaging SFE5
against the actual exponential lag gives

    (n_(eta,t)^i-lambda_0 mu_t^i)*g_ell
      =lambda_0 int_0^t eta^(-1)e^(-u/eta)
           mu_t^i*(Gamma_(gamma,u)-delta_0)*g_ell du
          +r_(eta,t)^i,

    sum_i ||r_(eta,t)^i||_1
                      <=C lambda_0 eta^(1+sigma)ell^(-sigma).
                                                               (SFE6)

No second source moment is used. The finite-source PREhistory
disintegration and all actual POSThistories are the same ones verified
in CST and ACE.

## SFE3. Relative fractional expansion of the exact stable copy

Use precisely EWR's spatial stable-copy density kappa_tau, of fixed
amplitude A>0. Its spatial scale is

    ell_tau=[A c_(d,sigma)/(1+sigma)]^(1/sigma)
                                                tau^(1+1/sigma).

For this subsection write it as g_ell. The unit stable density satisfies

    c(1+|x|)^(-d-sigma)<=g(x)<=C(1+|x|)^(-d-sigma),
    |D^j g(x)|<=C_j(1+|x|)^(-d-sigma), j=1,2.          (SFE7)

These exact primary-source inputs were checked in the companion audit
of ACE: Hou--Zhang, arXiv:2410.18614v2, Theorem 1.1 (1.13)--(1.14),
constant coefficient, followed by the q=0 marginal estimate in Lemma
1.5 (1.17). They concern only the independent copy. They are not a heat
kernel estimate for the measurable original row.

Define the UNNORMALIZED spatial gamma-stable generator by

    L_gamma f(x)=PV int [f(x+z)-f(x)]|z|^(-d-gamma)dz
                =(1/2)int delta_z^2 f(x)|z|^(-d-gamma)dz.      (SFE8)

There is a structural constant C such that

    |L_gamma g_ell(x)|<=C ell^(-gamma)g_ell(x).         (SFE9)

Here the strict inequality gamma>sigma is useful. To check SFE9 at
ell=1, for |z|<=1 the derivative bounds and bounded relative score in
SFE7 imply `|delta_z^2 g(x)|<=C|z|^2g(x)`. For |z|>1 one needs

    int_(|z|>1) g(x+z)|z|^(-d-gamma)dz<=C g(x).

If |x|>=2, split at |z|=|x|/2. On the first part `g(x+z)<=Cg(x)`;
on the second part the kernel is at most `C|x|^(-d-gamma)` and the
integral of g is at most 1. The latter is bounded by Cg(x) because
gamma>sigma. Bounded x is immediate from SFE7. Scaling proves SFE9.

The particular source density SFE2 gives an exact second-difference
representation:

    Gamma_(gamma,u)*g_ell-g_ell
       =(c_gamma u^gamma/2) int delta_z^2 g_ell
                                (u^2+|z|^2)^(-(d+gamma)/2)dz.

Consequently, for `0<u<=ell`,

    |Gamma_(gamma,u)*g_ell-g_ell-c_gamma u^gamma L_gamma g_ell|
                          <=C(u/ell)^2 g_ell,        (SFE10)

pointwise. Indeed at ell=1 the absolute kernel difference is at most

    C |z|^(-d-gamma) min(1,u^2/|z|^2).

For |z|<=1, the relative second-difference estimate reduces the radial
integral to

    u^gamma int_0^1 r^(1-gamma) min(1,u^2/r^2)dr<=C u^2.

For |z|>1 use the convolution bound proving SFE9, and the extra factor
u^2. Scaling gives SFE10. For `u>ell`, the weaker L1 bound

    ||Gamma_(gamma,u)*g_ell-g_ell-c_gamma u^gamma L_gamma g_ell||_1
                                      <=2+C(u/ell)^gamma

suffices. Its integral under `eta^(-1)e^(-u/eta)du` over u>ell is at
most `C(eta/ell)^2` when eta<=ell. No unbounded source moment has been
silently substituted in this tail estimate.

Put

    A_(eta,gamma)(t)=int_0^t eta^(-1)e^(-u/eta)u^gamma du,
    0<=A_(eta,gamma)(t)<=Gamma_Euler(1+gamma)eta^gamma.  (SFE11)

Let `p_i=mu_t^i*g_ell`, and define the formal colored approximation

    bar N_i=lambda_0[p_i+c_gamma A_(eta,gamma)(t)L_gamma p_i].
                                                               (SFE12)

Convolution of SFE9 with each nonnegative colored prior gives
`|L_gamma p_i|<=C ell^(-gamma)p_i`. Thus, for a fixed structural
`c_*>0`, whenever eta<=c_*ell,

    bar N_i>=lambda_0 p_i/2,                          (SFE13)

and bar N_i has the same colored mass as lambda_0 p_i. In particular
SFE12 is a positive population, not a signed formal density inserted
into the quadratic perspective. Combining SFE6 and SFE10 gives the
uniform-in-t actual approximation

    delta:=sum_i ||n_(eta,t)^i*g_ell-bar N_i||_1
          <=C lambda_0[(eta/ell)^2
                                  +eta^(1+sigma)ell^(-sigma)]. (SFE14)

The equality and positivity at t=0 are exact: A_(eta,gamma)(0)=0 and
the seed gives n_(eta,0)^i=lambda_0 mu_0^i.

## SFE4. Signed information term and the refitting square

Write `p=p_0+p_1`, `q=p_1`, `b=q/p`, and let `P,Q,B` be the analogous
actual age quantities. Put

    E=int q^2/p,   E_eta=int Q^2/P,
    d_eta=E_eta-lambda_0 E,
    R_eta=int p(B-b)^2.

All integrals in this subsection are over physical observation x.
At positive ell, bounded relative derivatives of the copy give bounded
first and second derivatives of b. In particular the nonnegative debit

    D_gamma(p,b)
      :=int p(x) int |b(x+z)-b(x)|^2 |z|^(-d-gamma)dz dx
      <=C ell^(-gamma)                                  (SFE15)

is finite. Self-adjointness of L_gamma and the exact product identity
give

    int [2b L_gamma q-b^2 L_gamma p]=-D_gamma(p,b).     (SFE16)

There is NO extra factor two in this definition: the full increment
integral in SFE15 is the carré term for the generator SFE8. Bounded
derivatives of b, integrability of p and L_gamma p, and gamma<2 justify
the cutoff and Fubini passages in SFE16.

For bar p=bar P/lambda_0, bar q=bar Q/lambda_0, and bar b=bar q/bar p,
the exact tangent identity for the quadratic perspective is

    bar E-lambda_0 E
      =-lambda_0 c_gamma A_(eta,gamma)(t) D_gamma(p,b)
         +lambda_0 int bar p(bar b-b)^2.              (SFE17)

SFE9 and SFE13 give `|bar b-b|<=C A_(eta,gamma)(t)ell^(-gamma)`.
The last term in SFE17 is therefore at most
`C lambda_0 eta^(2gamma)ell^(-2gamma)`.

The quadratic perspective is 1-Lipschitz in the two nonnegative colored
components. Hence `|E_eta-bar E|<=delta`. The mismatch under the
ORIGINAL density is also controlled without taking a square root:

    bar P|B-bar b|^2
              <=|Q-bar Q|+|P-bar P|,
    lambda_0 int p|B-bar b|^2<=4delta,

where the second line uses bar P>=lambda_0 p/2. Combining these bounds
with SFE17 gives

    |d_eta+lambda_0 c_gamma A_(eta,gamma)(t)D_gamma(p,b)|
             +lambda_0 R_eta
      <=C lambda_0[(eta/ell)^2
                   +eta^(1+sigma)ell^(-sigma)
                   +eta^(2gamma)ell^(-2gamma)].       (SFE18)

This proves the refitting term is `o(eta^gamma)` at every fixed ell.
The strict conditions gamma<2 and gamma<1+sigma in SFE1 pay the two
actual-law remainder exponents. Merely knowing an O(eta^gamma) joint
variation would not suffice for this step; the positive approximation
and its relative bounds are essential.

## SFE5. The heavy source still has genuine full signed currents

CST's weighted LVM argument extends to SFE2 without a second source
moment. Choose

    max(0,sigma-1)<beta<sigma/2,   q=1+beta>max(1,sigma).

The original upper stable bound and bounded initial velocity give
`E sup_(t<=T)|V_t|^(2beta)<infinity`. At fixed eta,
`sup T_eta<=lambda_0+eta^(-1)N_source(T)` and the Poisson count has a
finite second moment. Thus
`E sup T_eta(1+|V|^beta)<infinity` by Cauchy--Schwarz.

Use the same increasing odd velocity test
`psi_beta(v)=v(1+v^2)^((beta-1)/2)` and bounded spatial primitive F as
LVM. The actual source/age product term is exactly

    +eta^(-1)F(X_source)psi_beta(V_POST)dN_source,

in addition to the damping and the full original-row terms. Its
compensator is finite because

    int |psi_beta(v+z)|Gamma_gamma(z)dz
                  <=C(1+|v|^beta+int |z|^beta Gamma_gamma(z)dz),

and beta<sigma<gamma. The full source POSTvelocity is retained. All
other LVM estimates are unchanged. They give the actual weighted local
q-moment bound, the same stable-copy local flux bound, and the output
entropy-flux boundary decay `C_(eta,H)R^(1/q-1)` at each fixed eta.

The possibly large constant C_eta is used only to remove the output
spatial cutoff before eta is sent to zero. It does not enter SFE18.
Thus W_eta and W below are the genuine signed spatial currents of the
actual populations; they are not currents defined only by rearranging
an information identity.

## SFE6. Exact four-face identity and the signed asymptotic

Fix `0<tau0<H`, `T>0`, `a>0` and the exact EWR weight
`w(t,tau)=exp[-a(t+tau)]`. Let `ell0=min_(tau0<=tau<=H)ell_tau>0`.
As in CST, `D=partial_t-partial_tau` and Dw=0. Since source jumps leave
both X and I unchanged, the actual spatial age balances have exactly
the affine reaction `eta^(-1)(lambda_0 mu-n_eta)`. Therefore

    D E_eta=W_eta-eta^(-1)d_eta
                             -lambda_0 eta^(-1)R_eta,
    D E=W.

For reference the complete FOUR-face functional is

 B_w(f)=e^(-aT) int_(tau0)^H e^(-a tau)f(T,tau)d tau
        -int_(tau0)^H e^(-a tau)f(0,tau)d tau
        +e^(-a tau0)int_0^T e^(-at)f(t,tau0)dt
        -e^(-aH)int_0^T e^(-at)f(t,H)dt.

The exact conservative current identity is

    W_(eta,w)-lambda_0 W_w
       =B_w(d_eta)+eta^(-1)int_rectangle w d_eta
                       +lambda_0 eta^(-1)int_rectangle w R_eta. (SFE19)

Every face and the ordinary-weighted posterior square is retained.
The initial face is exactly zero because of SFE3's seed.

For every fixed t>0,

    A_(eta,gamma)(t)/eta^gamma -> Gamma_Euler(1+gamma).

The discrepancy at the initial time causes no loss: directly by Fubini,

    int_0^T [Gamma_Euler(1+gamma)
                     -A_(eta,gamma)(t)/eta^gamma]dt
                       <=eta Gamma_Euler(2+gamma).           (SFE20)

Apply SFE18 uniformly on the fixed copy rectangle. All four faces of
d_eta are O(eta^gamma); after division by eta^(gamma-1) they vanish.
The reaction remainder and the refitting square divided by eta^gamma
vanish because of SFE1. SFE19 therefore proves the signed limit

    lim_(eta->0) eta^(1-gamma)
                    [lambda_0 W_w-W_(eta,w)]
      =lambda_0 c_gamma Gamma_Euler(1+gamma)
                    int_rectangle w D_gamma(p,b) >=0.        (SFE21)

An explicit version is useful to show the dependence on the copy floor.
For `eta<=min(1,c_*ell0)`, the absolute difference between the two sides
of SFE21 BEFORE taking the limit is at most

    C lambda_0 [eta ell0^(-gamma)
                +eta^(2-gamma)ell0^(-2)
                +eta^(1+sigma-gamma)ell0^(-sigma)
                +eta^gamma ell0^(-2gamma)].                  (SFE22)

Here C depends on the fixed rectangle, source, copy and structural
parameters, not on regularity of the original row or phase law. To
check the faces, SFE18 and SFE15 give
`|d_eta|<=C lambda_0[eta^gamma ell0^(-gamma)
 +(eta/ell0)^2+eta^(1+sigma)ell0^(-sigma)
 +eta^(2gamma)ell0^(-2gamma)]`; their normalized errors are bounded by
SFE22. The bulk errors follow directly from SFE18. Equation SFE20 pays
the remaining coefficient discrepancy. No unrecorded initial boundary
layer is omitted.

## SFE7. Precise scope and remaining use

SFE21 holds for every sigma in (0,2), for an admissible fixed genuine
source channel of the unchanged full row, and for the SAME actual
immutable label and EWR spatial copy. It identifies a nonnegative
fractional-information debit as the first signed defect between two
genuine spatial currents. Since gamma>1, the unnormalized currents still
satisfy `W_(eta,w)->lambda_0 W_w` on each fixed rectangle, consistent
with CST.

This is not a proof that W_w is nonpositive or small. It does not bound
W_(eta,w) from above, and neither current is known to have a favorable
absolute sign. Iterating the source-age transform would introduce a new
nonconservative population, different source weights and count costs;
it cannot be declared another copy of the original law. The source is
linear and actual, not the nonlinear `psi(E[T_eta|phase])mu` population.

The theorem is conservative. If an application kills trajectories, its
true weighted POST-age death sources and exact removal segments must be
added to SFE19 as in CST7; small unweighted death probability alone does
not pay those terms. No such terms are present in the law considered
here. Finally, SFE22 displays a deteriorating copy-floor dependence;
SFE21 does not by itself assert fine-copy integrability or a limit at
tau0=0.

## Source ledger

- CST: `alternative_centered_source_age_spatial_current_transfer.md`,
  `884c5052649665bcac71244547ff76267aeabbb1`; read in full for the exact
  genuine-source disintegration, weighted LVM and current identities.
- Copy derivative/relative-score audit:
  `alternative_audit_age_entropy_and_stable_copy_extension.md`,
  `4d432485ec57590189b82210ab8779f74d39a987`; its primary source is
  Hou--Zhang, https://arxiv.org/html/2410.18614v2, Theorem 1.1 and
  Lemma 1.5 as specified in SFE3.
- EWR: `../2026-11-02-evening/root_exponential_rectangle_current_reduction.md`,
  `eef042befe06f2fde5a5e206bba7b154bb39a08b`.
- LVM: `../2026-11-02-evening/trace_actual_local_velocity_moments.md`,
  `40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878`.
- Corrected ACE: `root_physical_age_coarse_entropy_from_source_coupling.md`,
  `09a30699710e351de160326ddc26c66e71ca1350`.

The exact repository target remains unresolved by this auxiliary result.
