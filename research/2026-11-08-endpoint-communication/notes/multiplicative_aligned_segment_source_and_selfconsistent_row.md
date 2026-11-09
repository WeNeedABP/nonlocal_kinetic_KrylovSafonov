# Multiplicative aligned sources and an exact self-consistent segment row

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`, following the
multiplicative aligned-source proposal from `/root`.
Abbreviation: MAS.
Status: **auxiliary actual-law construction and exact identities;
independent audit requested.** The final copied-current estimate and
the unrestricted target remain unresolved.

Unlike additive CAP, the multiplicative construction below inserts the
segment receiver of the WEIGHTED incoming population itself. A small
positive resolvent additionally makes that tensor the tensor of the
COMPLETE diagonal tilted row. The explicit source is never added a
second time to that complete row.

## 1. Fixed actual law and the multiplicative diagonal

Start with one conservative actual kinetic law, `X'=V`, an immutable
initial tag `I`, no continuous velocity martingale, zero symmetric
truncation drift, and predictable increment-even density

    K_s(w)=k_s(w)nu(w),
    lambda_*<=k_s(w)<=Lambda_*.

The full past and tag may be retained. No common state-only row or
Markov uniqueness is assumed. Source flags are fresh auxiliary marks
of these SAME physical jumps.

First fix any even finite channel `c_R(s,w)<=K_s(w)` with rate
`a_R(s)<=abar_R`. Choose `f>=0`, smooth, with finite displayed norms,
and

    int_0^infinity f<=F_0<infinity,
    theta=exp(-F_0),
    g_s^L=f(L-s)/abar_R,   0<=s<=L.                 (MAS1)

For each `L` let

    W_t^L=exp[-int_0^t g_s^L a_R(s)ds]
                 prod_(s<=t, source)(1+g_s^L),
    0<=t<=L.                                       (MAS2)

Equivalently `dW_t^L=W_(t-)^L g_t^L(dN_R-a_R dt)` and `W_0=1`.
This is the positive stochastic exponential, rather than the affine
compensated count. Bounded finite source intensity and bounded `g`
on every fixed horizon give a true square-integrable martingale. In
the filtration retaining `I`,

    W_t^L>=theta,
    E[W_t^L|I]=1,
    E|W_t^L-1|^2
       <=exp[abar_R^(-1)int_(L-t)^L f(r)^2dr]-1.     (MAS3)

For the last estimate, the square product has drift
`W_(s-)^2 (g_s^L)^2 a_R(s)ds`; Gronwall gives the stated bound.
No independence of the source count and its physical future is used.

Define the actual positive populations

    rho_(t,tau)^i=E[1_(I=i) W_t^(t+tau) delta_(Z_t)],
    mu_t^i=E[1_(I=i)delta_(Z_t)],
    delta_R={exp[||f||_2^2/abar_R]-1}^(1/2).         (MAS4)

They retain the original tag masses and satisfy

    rho^i>=theta mu^i,
    sum_i||rho^i-mu^i||_TV<=delta_R.                 (MAS5)

The TV convention is full variation mass. Every common independent
observation contracts the same bound.

## 2. The copy derivative and the exact weighted source

Set `L=t+tau` and `D=partial_t-partial_tau`. In coordinates `(t,L)`,
`D` differentiates physical time while keeping `L` fixed. All age
derivatives of `f(L-s)` therefore cancel. This statement includes
the exponential compensator, not just the product at source times.

For a fixed source channel one can also check the cancellation by
differentiating the logarithm in `L`:

    partial_L log W_t^L
       =-abar_R^(-1)int_0^t f'(L-s)a_R(s)ds
          +sum_(s<=t, source) f'(L-s)/(abar_R+f(L-s)).

This same term appears in both `partial_t` and `partial_tau`; it
does not remain in `D`. The new current-time source jump and its
compensator are the terms in MAS2.

For a smooth phase test, the product `W phi(Z)` gives the directed
FULL-PHASE equation with the weighted original generator and source

    f(tau)/abar_R [A_R[W]-D_R[W]],                  (MAS6)

where, before taking any copy,

    <A_R[W]^i,phi>
       =E[1_(I=i)W_(t-) int c_R(t,w)phi(X_t,V_t+w)dw],
    <D_R[W]^i,phi>
       =E[1_(I=i)W_(t-) a_R(t)phi(X_t,V_t)].         (MAS7)

These are the TRUE POSTreceiver and incoming partner of the WEIGHTED
population. The simultaneous jump of `W` and `V` is exactly the
POSTevaluation in MAS7. Their tagged masses and spatial projections
agree. The spatial directed source is zero.

The diagonal terminal tilt by `W_T^L` has physical jump density

    K_s^L(w)=K_s(w)+g_s^L c_R(s,w).                 (MAS8)

It is even. Because the extra finite channel is even and has finite
small-mark first moment, it adds no symmetric-truncation drift.
For compact segment sources its full first mark moment is finite.
MAS8 follows from the same product formula, or directly from the
marked-jump compensator under the positive likelihood.

There are TWO equivalent conventions: weighted original row plus
MAS6, or the complete tilted row MAS8 with no separate phase source.
Using the complete row and adding MAS6 again would double-count it.

With a fixed SSR channel `c_R[k]`, its true birth is the segment
tensor of the weighted ORIGINAL row `k`. In general that is not
the segment tensor of `k+g c_R[k]/nu`. The next section removes this
particular mismatch exactly.

## 3. A positive resolvent aligns the source with the complete row

Fix `R>0` and set

    gamma=lambda_*/(2 Lambda_*),
    c_a=lambda_* |S^(d-1)|/[2(2-sigma)],
    abar_R=c_a R^(-sigma).                          (MAS9)

For any bounded even multiplier `q`, define the positive linear
operator on mark space

    B_R[q](r e)=1_(r<R) r^(1-d)
                         int_r^R (u-r)u^(-1-sigma)q(u e)du,

    (P_R q)(w)=gamma R^(-2)|w|^(d+sigma)B_R[q](w).
                                                               (MAS10)

The SSR Jacobian and domination computation give

    ||P_R q||_infinity<=gamma ||q||_infinity/2.       (MAS11)

Assume from now on

    0<=f(r)/abar_R<=1.                              (MAS12)

At each physical prehistory and each fixed `L`, set

    q_s^L=(Id-g_s^L P_R)^(-1) k_s
         =sum_(n>=0) (g_s^L)^n P_R^n k_s,

    c_R^L(s,w)=gamma R^(-2)B_R[q_s^L](w).            (MAS13)

This is a genuine uniformly convergent positive Neumann series on
bounded even mark functions; `gamma/2<=1/4` and `g<=1`. It is
predictable and measurable in `L`. In particular,

    lambda_*<=q_s^L<=2 Lambda_*,
    0<=c_R^L(s,w)<=lambda_* nu(w)/2<=K_s(w)/2,
    a_R^L(s)<=abar_R.                               (MAS14)

The finite constant-rate dominating source is

    c_R^dom(w)=gamma R^(-2)B_R[2 Lambda_*](w).

Its rate is exactly `abar_R`, and it lies below the original lower
floor. Mark this ONE finite source in the original physical law,
then use fresh uniforms to select `c_R^L/c_R^dom` for each `L`.
This realizes every `N_R^L` on one common space. It does not replace
any postjump physical future or assign a row to an observed state.

Use MAS2 with this explicitly `L`-parametrized channel and its true
compensator `a_R^L`. MAS3--5 remain valid with the same constants.
Along a fixed diagonal `L` the channel is predictable and fixed as a
function of physical time/history. By MAS13,

    k_s+g_s^L c_R^L(s,w)/nu(w)=q_s^L(w).             (MAS15)

Therefore the COMPLETE actual diagonal tilted row is exactly `q^L`.
Its stronger elementary bounds are

    lambda_*<=q_s^L(w)<=Lambda_*+lambda_*/2.          (MAS16)

Let `J_R[q;W]^i` be the genuine positive jump-segment tensor obtained
by averaging the JSF segment formula with `1_(I=i)W_(t-)` and the
multiplier `q_t^L`. Equations MAS10 and MAS13 give exactly

    A_R^L[W]^i=gamma R^(-2) tr J_R[q;W]^i.           (MAS17)

Retaining the actual direction mark gives the full matrix equality.
Since `q` is the actual complete row under the diagonal tilted law,
MAS17 is now the segment tensor of that same complete physical
current and its same incoming population.

Its incoming partner remains

    D_R^L[W]^i=E[1_(I=i)W_(t-) a_R^L(t)delta_(Z_t)],
    a_R^L=gamma/(2R^2)int_(|w|<=R)|w|^2 q_t^L(w)nu(dw).
                                                               (MAS18)

It is the exact incoming truncated-covariance trace. It is not
replaced by `abar_R rho`. Both sides preserve the same source tag
mass, which need not equal the ordinary tag fraction.

The factor `gamma` in MAS9 is intentionally half the corresponding
`lambda_*/Lambda_*` choice in SSR. It leaves enough room to realize
the self-consistent channel inside the ORIGINAL lower floor. All
normalizations in MAS17--18 use this displayed `gamma`.

## 4. Why horizon-dependent thinning introduces no omitted D-source

In the self-consistent construction, `N_R^L` and `a_R^L` themselves
depend on `L`. It would be incorrect to differentiate them in tau
while treating their physical-time dependence as unchanged.

The valid proof changes variables to `(t,L)` first. For each fixed
`L`, MAS2 is its actual stochastic-exponential equation. Integrating
that equation against compact tests in `(t,L)`, then using Fubini,
gives the weak `D`-equation in `(t,tau)`. No `partial_L` term occurs
because `D L=0`. This remains valid even if the fresh thinning
indicators are not differentiable in `L` pathwise. A selection jump
on a set of constant `L` has zero derivative in the direction `D`.

For the exterior faces, continuity is also available at fixed
parameters. The resolvent is continuous in `g`, and the common
dominating channel has only finitely many proposals on a finite
horizon. For any convergent deterministic sequence of horizons,
their finitely many thinning thresholds converge; almost surely no
fresh uniform equals the limiting threshold. The exponential weights
then converge pathwise. The bound by a fixed exponential of the
finite dominating count is integrable to every fixed power. Hence
the populations vary in total variation continuously with `L` at
fixed physical time. This is a fixed-radius limit; no uniform rate
as `R` tends to zero is claimed from this argument.

The actual source flag under the tilted law has intensity
`(1+g)c_R^L`, whereas the explicit pair MAS7 uses `c_R^L` and the
tilted incoming population. If a separate event interpretation under
that law is desired, thin those flagged events further by `1/(1+g)`.
This yields the genuine channel `c_R^L` there. The original source
count is not silently called a rate-`a_R^L` count under both laws.

## 5. The native TSC margin survives the complete diagonal tilt

Now take the EXACT raw TSC law of AHB/RTC as the original law.
Its structural constants are

    lambda_*=lambda_target/2,
    Lambda_*=Lambda_target+lambda_target/2,

and, on that law,

    Y=I+(1-2I)U_alpha=Y_0+N-A,
    dA>=c_0 C_U dt,
    c_0=lambda_target/4=lambda_*/2,
    C_U=int|delta_w^2 U_alpha|nu(dw).                (MAS19)

The original native/annulus realization has already been completed
before adjoining these source flags and weights. Equivalence under
the positive finite-horizon likelihood retains its pathwise
decomposition, all true exits, and all POSTvalues.

Under the diagonal law of density `W_T^L`, the local martingale `N`
has compensator shift `g_s^L int c_R^L Delta_w Y dw ds`. The extra
finite channel is even, so

    |g_s^L L_(c_R^L)Y|
       <=g_s^L lambda_*/4 C_U
       <=c_0 C_U/2.

Define the ACTUAL new increasing compensator by

    A_t^L=A_t-int_0^t g_s^L L_(c_R^L)Y_s ds.

Then

    dA^L>=dA/2>=c_0 C_U dt/2,
    dA^L<=3dA/2,
    Y=Y_0+N^L-A^L                              under Q^L.
                                                               (MAS20)

Thus the original strict full-curvature margin pays this entire
additional actual jump channel. This is a direct semimartingale
calculation, not a transfer of the old field budget by an arbitrary
change of measure.

For the simpler fixed SSR source before the resolvent construction,
the same argument works if `sup g` is chosen sufficiently small:
`c_R<=Lambda_* nu/2` and `sup g<=lambda_*/Lambda_*` suffice. The
self-consistent choice MAS13 has the smaller bound in MAS14, so
MAS12 already suffices.

The new stable interval MAS16 is uniform in `R,L,f`. AHB's range
estimate applies to this actual law with that fixed upper bound.
Repeating its supermartingale, integration-by-parts, and clipping
calculation therefore gives, for `T<=L`,

    E_(Q^L) A_T^L <=C D_alpha(T),
    E_(Q^L) (A_T^L)^2 <=C[D_alpha(T)+D_alpha(T)^2],
    E_(Q^L) int_0^T C_U ds <=C D_alpha(T),
    sup_(t<=T) E_(Q^L)|clip U_alpha(t,Z_t)-I|
       +E_(Q^L) TV(B_(Q^L)^F;[0,T])
       +E_(Q^L)[M_(Q^L)^F]_T <=C D_alpha(T).         (MAS21)

The full continuous martingale bracket is retained. Constants have
the explicit all-horizon dependence through `D_alpha(T)` and are
uniform in the displayed source parameters subject to MAS12 and
the structural bounds. Initial tag laws are unchanged because
`E[W_T^L|F_0]=1`.

These are DIAGONAL estimates. They do not assert that varying physical
time at fixed tau follows one tilted law. On a rectangle, integrate
first on the actual `L=t+tau` diagonals. A terminal-time strip of
length one costs one copy of the uniform bound; a general finite
rectangle costs its finite range of `L`.

If one uses the weighted original-row convention in MAS6, the original
clipped drift satisfies

    B_(Q^L)^F=B_Q^F+int g_s^L L_(c_R^L)F_s ds.

The actual full clipped-curvature estimate (from the same Tanaka
calculation as CSM10) pays the last term. The original weighted jump
energy is bounded by the complete-row jump energy because `q>=k`.
Thus LCV's explicit original-field variation and bracket terms also
have `O(D_alpha(T))` diagonal budgets. The two generator conventions
remain consistent; neither discards a field/source product term.

## 6. Weighted source squares and the complete phase current

After the same independent joint kinetic copy, let `rho_i` denote
the copied weighted phase density, and define

    m_i=abar_R^(-1)(D_R^L[W]^i*k_tau),
    h_i=abar_R^(-1)(A_R^L[W]^i*k_tau).

Here the letter `h` denotes the POSTpopulation, not an age parameter.
One has

    0<=m_i<=rho_i,
    int h_i=int m_i.                                (MAS22)

For `b=rho_1/rho` and `r_rho=pi_1-int rho b^2`, the exact full-phase
source under the original-row convention is

    S=f(tau)[Err_m(b)-Err_h(b)]<=f(tau)r_rho.         (MAS23)

There is no ordinary-floor loss in this inequality: its incoming
partner is dominated directly by the SAME weighted population.
The negative true receiver square is exactly the square against
`gamma R^(-2) tr J_R[q;W]/abar_R`, with its actual copy and field/tag.

Let `T_k` be the passive residual phase-information current of the
weighted original row, and `T_q` that of the complete tilted row,
both with the same reference additive copy subtracted. Then exactly

    D E(rho)=T_k+S=T_q.                             (MAS24)

Consequently, along `t=L-tau`,

    int T_k/(r_rho+eta) d tau
       >=log[(r_coarse+eta)/(r_fine+eta)]-int f,

    int T_q/(r_rho+eta) d tau
       =log[(r_coarse+eta)/(r_fine+eta)].             (MAS25)

The endpoints are the actual different physical times on that
diagonal. No same-time face has replaced them. The source square in
MAS23 may be used with `T_k`; it must not be added again to `T_q`.

For the common live clipped field, MAS23 has the exact analogue

    S_F=f{Err_m(F_pre,m_F)-Err_h(F_post,m_F)}
                                               <=f r_F,

where `m_F=E_rho[F|O]` and `r_F=E_rho Var(F|O)`. Both field values
are evaluated at their true physical phases. This is LCV's
second-moment source identity with the stronger incoming domination
in MAS22. It does not assume that a source preserves the field's
value, mean, or second moment.

## 7. All four spatial faces and native copy limits

Let `E_rho^X` and `E_mu^X` be copied spatial square information.
MAS6 has zero spatial source, so each full physical-plus-copy spatial
current satisfies its exact directed continuity identity. On
`[t_*,T] x [tau_0,H]`, with
`w=exp[-a(t-t_*+tau)]`, `a>0`,

    W_(rho,w)-W_(mu,w)=B_w(E_rho^X-E_mu^X),           (MAS26)

where

    B_w(d)= e^(-a(T-t_*)) int_(tau_0)^H e^(-a tau)d(T,tau)d tau
              -int_(tau_0)^H e^(-a tau)d(t_*,tau)d tau
              +e^(-a tau_0)int_(t_*)^T e^(-a(t-t_*))d(t,tau_0)dt
              -e^(-a H)int_(t_*)^T e^(-a(t-t_*))d(t,H)dt.

Every outer face is retained; the physical initial difference is zero
only if `t_*=0`. The binary perspective is one-Lipschitz in colored
masses. MAS5 therefore gives

    |W_(rho,w)-W_(mu,w)|<=4 delta_R/a.                (MAS27)

This compares complete SIGNED currents. It does not compare their
positive parts. Actual positive-copy local moments and output cutoffs
can be justified on each diagonal tilted law using its uniform stable
interval MAS16, then integrated over `L`. All physical tails and true
exit values are retained.

At a fixed radius and profile `f`, the continuity in Section 4 and
the ordinary approximate-identity characterization of Bayes risk give
the zero-copy information faces. No zero-copy Lebesgue density is
assumed. For a piecewise choice of radii or of `f`, genuine interface
selection faces still occur unless the parameter depends only on `L`.
Their magnitude is bounded by the sum of the two corresponding
`delta_R` bounds, exactly as in DRS; they are not declared to vanish.

At fixed `f`, `abar_R` is comparable to `R^(-sigma)`, so
`delta_R=O(R^(sigma/2)||f||_2)` as `R` tends to zero. Dyadic radius
changes therefore have the same summable TV faces as DRS. Under a
regularized logarithm the cost is their TV sum divided by `eta`.

For the raw native sharp family, coarse unit-copy overlap follows
from the floor in MAS5 and ordinary tightness, or from the uniform
actual-law moments in MAS16. Fine-copy field prediction follows from
the bounded continuous common clipped field and MAS21, after fixing
the native field and the source parameters. On late diagonals
`L in [2,3]`, the coarse strip is `[1,2]` and the fine strip is
`[2-tau_0,3-tau_0]`; both are retained. Choosing the fine floor only
after those fixed parameters makes its integrated tag risk
`O(D_alpha(3))`. For the live-field conditional variance the fine
limit is exactly zero. No quantitative fine-copy modulus is asserted.

## 8. Supported new interface and unresolved step

The construction gives all of the following on one original actual
path space with its explicitly parameterized genuine source marks:

1. A positive multiplicative population with an ordinary floor,
   controlled variation, and exact directed source of its own weighted
   incoming/POST pair.
2. A positive mark-space resolvent for which the retained receiver
   tensor is the tensor of the COMPLETE actual diagonal tilted row.
3. A native raw TSC drift with at least half of its original full
   curvature margin, so all required field budgets are supplied
   directly on those actual tilted laws, uniformly in the small radius.
4. The complete source square, generator convention, true source-rate
   change, all physical/copy faces, and native order of limits.

This improves an alignment premise; it is not yet a sign estimate for
the current. In particular MAS24 must not be rewritten as
`D E=T_q+S`. The complete row already contains that source action.
The coefficient covariance and complementary large-jump action remain
in `T_q`, with the exact tensor `J_R[q;W]` now available on the same
population. The next mathematical task is to use this alignment in a
signed estimate retaining the receiver square, rather than treating
physical fidelity as a copied-posterior comparison.

Supporting frozen references: SSR `8f47f6ada11c42eeccc6981fd85bf13532666ea2`;
SLC `6f839e31065f19a7f1d23f904088410ed41dde6e`;
CAP `8d7628339d889c1fb8b759d78be4474338b9de7e`;
AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`;
RTC `63823e2abd360d50e506a018ab3124928fd72626`;
LCV `f066d819b4eb1a71c447b6ac84d110b2e2c0553c`;
DRS `c4820fec4f07e483e4896b82d268cd71a911dd2a`.
The new resolvent and all multiplicative identities are derived above.
