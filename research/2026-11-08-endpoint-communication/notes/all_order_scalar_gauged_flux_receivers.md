# All-order scalar localized flux receivers after an exact outer gauge

Date: 2026-11-09 UTC. Author: `/root`. Abbreviation: AGF.
Status: **new auxiliary construction; independent audit requested.**
The unrestricted target and the normalized positive-age covariance
estimate remain open. The globally defined flux below is signed;
only its specified receiving localization is positive.

## 1. Inherited renormalization and the new source objective

The full scalar Taylor flux is already NAE above order one. At orders
at most one, RAE already constructs a signed renormalized full flux
whose second derivative is the original forward operator:

- NAE, `../../2026-10-30-window/cutoff_nonlocal_angular_adjoint_exclusion.md`,
  blob `de94b4b5e03aa17171988dd6d7b3f8d36cb6eb44`.
- RAE, `../../2026-10-30-window/scalar_renormalized_angular_adjoint_all_orders.md`,
  blob `03a7b6bf2967a41c6b9ab457accb72270e640022`.
- RAE independent audit,
  `../../2026-10-30-window/current_audit_renormalized_angular_flux.md`,
  blob `bdd659bc6a7b3ad941431c8d823dae4a52dbe956`.

The complete sources were read. Renormalization itself is not a new
discovery here. The present construction chooses a departure-wise
constant gauge separately on each OUTER annulus so that a fixed
receiving localization is positive. It then supplies an actual
weighted source, a paid annular reveal, and a normalized birth-current
bound at **every scalar order `0<sigma<2`**.

Other complete inputs are EAS, blob
`82d96c4214e4f1670b56d9ffdcda025aee382d0f`; FLS,
`817f3d4f519649256f097195eefc1ded52737b12`; FBC,
`d9cb6f9af96966330d863a87a00cc414aae1ad03`; and the same GSB,
SSR/SLC, CBR, RTC and LHP interfaces recorded there. The large-annulus
reset construction also follows the independently developed FAR
interface, `full_scalar_flux_annular_reveal_and_normalized_birth.md`,
blob `db7602eb027fb385a6367eb568d494b47da9d89e`. AGF changes its
outer flux by a genuine constant gauge and therefore does NOT inherit
FLS's vanishing-mean normalization or exact flux-measure invariance.

Fix `d=1`, `0<sigma<2`, and an actual predictable even row
`lambda_*<=k(z,w)<=Lambda_*`. The incoming history z retains its
physical position x, velocity u and immutable tag I. All original
large marks are kept. Let `psi_M(v)=psi(v/M)`, with a fixed smooth
`0<=psi<=1`, equal to one on `[-1,1]` and supported in `[-2,2]`.
Fix M>0 and use annuli `(a/2,a]` as in EAS.

## 2. A global constant gauge on each outer annulus

For each row define

    B_a(z,r)=1_(|r|<a)
        int_(max(a/2,|r|))^a (q-|r|)q^(-1-sigma)k(z,q)dq.
                                                               (AGF1)

This is the exact scalar segment kernel of that original annulus.
At every order it is finite, even, globally Lipschitz, and

    |B_a'|<=C_1 a^(-sigma),
    B_a''=1_(a/2<|r|<a)k(z,|r|)|r|^(-1-sigma)dr
              -2[int_(a/2)^a k(z,q)q^(-1-sigma)dq]delta_0.
                                                               (AGF2)

The constant C_1 is structural. For a>M put

    chi_a(u)=1_(|u|<=a+2M),
    b_a(u)=4 C_1 M a^(-sigma) chi_a(u),
    Btilde_a(z,v)=B_a(z,v-u)-B_a(z,-u)+b_a(u).      (AGF3)

This definition is made for **all receiving velocities v**, before
any cutoff. The subtracted and added terms are constant in v.
For `|v|<=2M`, the difference in AGF3 has absolute value at most
`2 C_1 M a^(-sigma) chi_a(u)`: Lipschitz continuity proves the
bound, and both original kernels vanish when `|u|>a+2M`.
Consequently, on that receiving interval,

    2 C_1 M a^(-sigma) chi_a
       <=Btilde_a<=6 C_1 M a^(-sigma) chi_a.         (AGF4)

For a<=M set simply `Btilde_a(z,v)=B_a(z,v-u)`.

Let `a_j=M 2^j`, `j in Z`. The globally defined flux is

    Jtilde_M^i(dx,dv)
       =E[1_(I=i)delta_X(dx)
                       sum_(j in Z) Btilde_(a_j)(z,v)dv].
                                                               (AGF5)

Its inner sum is the ordinary finite positive flux `J_(<=M)`.
For outer annuli and v in any fixed compact,

    |B_a(z,v-u)-B_a(z,-u)|<=C_1 |v|a^(-sigma),
    |b_a(u)|<=4C_1 M a^(-sigma).

The outer series therefore converges absolutely and uniformly on
that receiving compact, uniformly in the incoming history. Together
with local integrability of the inner finite flux, this proves local
finiteness of AGF5 against any finite incoming measure, without any
velocity moment assumption. In particular the reference `B_a(z,-u)`
never evaluates an untruncated logarithmic singularity: only outer
annuli are subtracted, and each is finite at zero.

Testing against a compact smooth function of receiving velocity kills
every constant gauge. Finite annular Taylor identities and the uniform
large-mark remainder `O(R^(-sigma)||phi||_infinity)` then give exactly

    partial_v^2 Jtilde_M=L_k^* mu.                  (AGF6)

This is the FULL original operator. No small-mark or large-mark tail
has been dropped. AGF4 implies `psi_M Jtilde_M>=0`. The global flux
need not be positive outside this receiving localization.

## 3. Positive component births and their exact normalization

Set `beta=2-sigma` and define

    n_j=a_j^beta                      if j<=0,
    n_j=M^2 a_j^(-sigma)              if j>=1,
    Z_sigma=sum_j n_j/M^beta,
    q_j=n_j/(M^beta Z_sigma).                       (AGF7)

Both geometric sums converge, so `sum q_j=1`. Let `r_M` be a
fixed smooth stable-tail probability density at velocity scale M,
with first and second relative scores `C/M` and `C/M^2`. For example
use the normalized density proportional to
`M^(-1)(1+v^2/M^2)^(-(1+sigma)/2)`.

Define background kernels, as densities in the RECEIVING v, by

    G_j(z,v)=p_(a_j^sigma)(v-u)               if j<=0,
    G_j(z,v)=chi_(a_j)(u) r_M(v)             if j>=1,

and the component birth kernels

    h_j(z,v)=(1/C_0){psi_M(v)Btilde_(a_j)(z,v)/n_j
                                             +G_j(z,v)}.      (AGF8)

Choose one structural C_0 large enough that `int h_j(z,v)dv<=1`
for every j and incoming state. For inner annuli, this follows from
the finite segment mass and the probability background. For outer
annuli, AGF4 gives a bounded mass times chi_a. Each kernel is
positive and retains the true incoming row and history.

The unlabelled birth is exactly

    g^i=sum_j q_j mu_i h_j
       =psi_M Jtilde_M^i/(C_0 M^beta Z_sigma)
                                   +(1/C_0)sum_j q_j mu_i G_j.
                                                               (AGF9)

The two backgrounds are explicit. The inner one is an even
translation mixture. The outer one is a stable reset with incoming
weight

    chi_M(u)=sum_(j>=1)q_j chi_(a_j)(u)
                    asymp min(1,(M/(M+|u|))^sigma).             (AGF10)

The comparison constants absorb the finite compact regime. The
receiving cutoff is not applied to the inner stable background;
doing so would destroy the same-prior comparison used below.

## 4. Normalized born current with every annulus revealed

For inner annuli, `h_j` is componentwise comparable with
`p_(a_j^sigma)(v-u)`. Multiplying the segment term by psi_M adds
only derivative costs at scale M, which is no smaller than a_j.
The distributional cusp coefficient is bounded by `C a_j^(-2)`.
Thus the complete EAS argument applies at scale a_j, including
its improved copied Hessian and its three order ranges.

For an outer annulus a>M, AGF4 and the reset background give

    c chi_a(u)r_M(v)<=h_j(z,v)<=C chi_a(u)r_M(v).

On `|v|<=2M`, every regular first and second derivative of its
cutoff segment is bounded respectively by
`C chi_a/M^2` and `C chi_a/M^3`. These are dominated by the
corresponding relative reset bounds. The only singular second
derivative is at `v=u`; its magnitude is at most
`C M^(-2)psi_M(u)delta_u`. In particular,

    |partial_v h_j|<=C M^(-1)h_j,
    |partial_v^2 h_j|
       <=C M^(-2)h_j dv+C M^(-2)psi_M(u)delta_u.    (AGF11)

After the same joint kinetic copy of horizon tau, let
`epsilon=tau^(1/sigma)<=M`. The reset density is at least `c/M`
on an epsilon-neighborhood of every `u` for which psi_M(u) is
nonzero. The copy's relative first score therefore gives the
same cusp comparison as EAS: the copied delta prior is bounded
by `C M/epsilon` times the copied birth. The resulting relative
Hessian is `C/(M epsilon)`, and the first score is `C/M`.
For epsilon>=M use the copy scores directly.

Let r_j(tau) and C_j(tau) be the component Bayes risk and CBR
nonnegative curvature-sensitive majorant for ANY admissible even
latent coefficient attached to that birth. Then

    C_j/r_j<=C B_sigma(a_j,tau)       for j<=0,
    C_j/r_j<=C B_sigma(M,tau)         for j>=1,      (AGF12)

where B_sigma is exactly EAS13. It is nonincreasing in its first
argument, and its integral down to zero is bounded by
`C[1+log(1+H/scale^sigma)]` at every `0<sigma<2`.

For the inner group, the SAME incoming prior followed by an
additive stable velocity convolution has nondecreasing Bayes risk
in its convolution time. Componentwise comparison and the
oppositely ordered covariance inequality therefore give EAS's
normalized bound after summing the inner q_j. The normalized
inner weights have finite mean absolute dyadic index.

For the outer group no risk ordering or common incoming tag fraction
is needed: every component has the SAME upper function B_sigma(M,tau).
Writing `r_rev=sum q_j r_j`, `C_rev=sum q_j C_j`, and using the
two group risks as lower bounds for the total denominator, gives

    int_0^H C_rev(tau)/r_rev(tau)dtau
                   <=C[1+log(1+H/M^sigma)].         (AGF13)

Zero-risk or absent-tag groups contribute zero. This is a normalized
REVEALED-annulus instantaneous birth theorem, not a current theorem
for the hidden aggregate or for positive-age descendants.

## 5. Actual gamma events and summable weighted-mark moments

Choose a gamma-stable probability Gamma_M as in GSB with shape
parameter `a_0/sigma`, where

    0<a_0<min(1,2-sigma).

For sigma>1 one may also use the sharp value `a_0=2-sigma`.
It has near-zero density comparable to
`M^(-a_0)|w|^(a_0-1)` and full stable outer tail; hence
`Gamma_M<=C M^sigma nu`. Mark the genuine additive channel
`kappa_M Gamma_M`, with `kappa_M=c_* M^(-sigma)`, in the original
lower floor. No physical jump is added or removed.

At each actual channel event of increment w, attach ALL the
nonnegative component marks

    H_j(z,w)=q_j h_j(z,u+w)/Gamma_M(w).              (AGF14)

They satisfy `int H_j Gamma_M<=q_j`. They need not be disjoint
indicator flags; they are nonnegative weights on a genuine event.
Let `1<p<=2`, with the strict condition `p<1+sigma`. Then

    sum_j [sup_z int H_j(z,w)^p Gamma_M(w)dw]^(1/p)<infinity.
                                                               (AGF15)

For inner annuli, stable comparisons give `H_j<=C`: on
`|w|<=M` the largest ratio is of order
`(a_j/M)^(2-sigma-a_0)<=1`, and beyond M it is of order
`(a_j/M)^2`. Its p-th moment is consequently at most `C q_j`.
The sum of `q_j^(1/p)` converges.

For outer annuli, `h_j<=C chi_a r_M(u+w)`, while Gamma_M is
bounded below by a structural multiple of r_M(w). The elementary
polynomial-weight inequality gives

    int r_M(u+w)^p Gamma_M(w)^(1-p)dw
       <=C(1+|u|/M)^((1+sigma)(p-1)).

Since chi_a restricts `|u|<=a+2M` and q_j is of order
`(M/a)^sigma`,

    sup_z int H_j^p Gamma_M
                           <=C(a/M)^(p-1-sigma).   (AGF16)

Its p-th roots sum precisely under the stated strict inequality.
In particular **p=2 is available whenever sigma>1**. This does
not contradict FLS's L2 obstruction: the present flux uses a
different departure-wise gauge and a different positive birth.

For a smooth f>=0 with `int f<=1-vartheta`, define

    W^j_(t,tau)=1+(kappa_M q_j)^(-1)
       int_0^t int f(tau+t-s)H_j(s,w)
                [N_M(ds,dw)-kappa_M Gamma_M(w)dw ds],
    rho_(t,tau)(J=j,dz,dI)=q_j E[W^j_(t,tau)delta_(Z_t,I)].
                                                               (AGF17)

Each W^j is at least vartheta and is a true Lp martingale along
fixed `t+tau`. The jump Taylor inequality for `|x|^p`, or the
isometry at p=2, and AGF15 give the JOINT tagged-state-label bound

    ||rho-pi||_TV<=C kappa_M^(1/p-1)||f||_p,
    pi_t(J=j,dz,dI)=q_j mu_t(dz,dI).                (AGF18)

The ordinary label is independent; actual descendants retain their
source history. Countable summation is justified by AGF15. The
unlabelled aggregate is the single compensated weight with mark
`sum H_j`, whose incoming mean is at most one and whose Lp moment
is bounded by Minkowski and AGF15.

The directed source in bin j is exactly
`q_j f(tau)(g_j-m_j)`, with true h_j-POSTbirth g_j and actual
incoming mass m_j<=mu. It preserves `(X,I,J)`. SLC therefore gives
the exact source square, its positive bound `f r_rho/vartheta`,
and the receiving refit identity in EAS23. The negative square is
not evaluated at a substituted birth posterior.

All four signed spatial-current faces and extra discrete-label
information are paid by AGF18, as in GSB/FAR. At sigma<=1 the
spatial flux is justified by the actual local-moment/output-cutoff
argument of LHP, not by an unavailable global first velocity moment.
The aggregate true receiver is the sum of a bounded-velocity flux
part, a reset stable-tail part, and an even stable-tail translation
mixture. Its conditional sub-sigma moments and weak-critical tails
are uniformly controlled. Apply those bounds after the actual
POSTevent, compensate its nonnegative mark, and then use the LVM
positive-copy local moments. This is the same order of limits as
EAS/FAR, with the bounded aggregate incoming mass and AGF15 replacing
a bounded event mark. No physical tail or exit value is deleted.

## 6. Fixed-horizon native fidelity at every order

Now use the actual raw TSC law, its corrected nonnegative own deficit
`D_alpha`, full raw absolute curvature `C_U`, conditional future
ledger, and weak-critical velocity tail, on one fixed finite horizon.
Fix M>=1 and let K>=4M. The inner flux birth is bounded above by
the ordinary finite segment birth at radius M; its stable translation
background is even, has uniformly bounded sub-sigma moments and is
dominated by a structural stable density. The usual even pairing
therefore gives an O(alpha) integrated true birth deficit.

The aggregate outer gauge-flux part is bounded by a structural
multiple of the aggregate reset kernel

    chi_M(u) r_M(v_rec).

For `|u|<=K`, the stable-tail comparison and AGF10 give

    chi_M(u) r_M(u+w)<=C_M(1+K) r_M(w).             (AGF19)

Indeed the translation ratio costs `(1+|u|/M)^(1+sigma)` and
chi_M pays its sigma power. The right side is a FINITE even
increment kernel. Pairing the nonnegative corrected deficit with
it gives `C_M K alpha`, including its full raw curvature and
Lyapunov correction. No integral of the nonintegrable bare nu
against the incoming deficit is substituted at small marks.

For `|u|>K`, the clipped receiving error is at most one and the
incoming outer mass is at most `C_M |u|^(-sigma)`. The actual
tail `P(|V|>K)<=C_T K^(-sigma)` gives `C_(T,M) K^(-2sigma)`.
The range/Lyapunov correction contributes O(alpha): the reset
and translation backgrounds have sub-sigma moments, and the
localized flux has bounded receiving velocity. Their weighted q
moments are bounded by the ordinary incoming q moment.

Thus the full aggregate true birth satisfies

    int_0^T <g_t,D_alpha>dt
       <=C_(T,M)[alpha K+K^(-2sigma)+alpha].        (AGF20)

Choose `K=alpha^(-1/(1+2sigma))`, after alpha is small enough for
K>=4M. This gives

    epsilon_alpha=alpha^(2sigma/(1+2sigma)).        (AGF21)

Applying the conditional future field/curvature ledger at every
true POSTevent, multiplying by its nonnegative aggregate mark and
only then compensating, proves for fixed f,T,M

    sup_(t<=T,tau>=0) E[W_(t,tau)D_alpha(t,Z_t,I)]
       +int_0^T E[W_(t,tau)C_U(t,Z_t)]dt
          <=C_(T,M)(1+||f||_infinity)epsilon_alpha. (AGF22)

The same true receiver tail and moments supply the ordinary common
physical decoder and the fine common-field information face. The
decoder may ignore J. These are fixed-horizon estimates; no uniform
long-history constant is inferred from the process-level Lp formula.

## 7. Gauge dependence, complement and the remaining obligation

The exact forward equation uses the GLOBAL signed flux from AGF5:

    partial_t mu+v partial_x mu
       =partial_v^2(psi_M Jtilde_M)
                 +partial_v^2((1-psi_M)Jtilde_M).   (AGF23)

The complementary receiving flux, including all gauge cancellations
and cutoff derivatives, remains. Only the first localized factor
is represented by the positive source in AGF9. A local uniformly
elliptic diffusion is not inferred from this identity.

Unlike FLS's decaying full flux at sigma>1, Jtilde_M has no imposed
vanishing-mean normalization. A bounded forward-null perturbation
can change its receiver-constant gauge. Its second derivative is
still zero, but the localized positive birth measure can change.
Thus FLS19's exact measure invariance is NOT imported. Any apparent
coefficient label carried only by this gauge must cancel with the
complement in a full operator argument.

The supported gain is an actual positive localized renormalized-flux
source at every scalar order, with countable revealed-bin control,
an integrated normalized birth-current bound, and an explicit native
fidelity rate. Positive-age descendants need not preserve the birth
scores. The signed temporal covariance estimate, its receiving
complement, and the higher-dimensional unrestricted problem remain
unresolved.
