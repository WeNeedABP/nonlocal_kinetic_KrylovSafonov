# Spatial freezing of the native selector and last-block spatial regularity

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **SFL32**, version 1.
Status: auxiliary full-path comparison and spatial marginal regularity,
written for independent audit. This does not prove native communication
or the unrestricted target.

## 1. Exact inputs and the improvement being tested

The selector, compatible metric, actual source law and height cutoff are
those of FSR32, blob `e902634da45d332d37d2bb5cf6a71edfc9b4d89a`, with
independent audit `ca64b49e5f169c5b330b1b886ee0c51fdd23518f`. The actual
conditional source supermartingale is UGL32, blob
`5c721217102b734b832735f360707121a55f0c78`, equation UGL11. For the
zero-birth native source one may use ZBU32, blob
`13364903477669cc33c67f721b252a011b191c57`, audit
`8cdb95cbcb92dc3cb72bc585b2434829d8358900`.

The spatial smoothing reference is the already established **NDF** theorem,
`research/2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md`,
blob `0f184cb691962419934f90accfa723bed27e1a36`. Its independent audit is
`6c5efb72f3213cace9b093f862d74cadf1b161c6`; its root reconstruction is
`ef27d915b8f85a4ab7ed970af3ace66ca7beb472`. All three texts were read in
full. NDF gives uniform spatial Fourier decay for a consistent Markov
velocity family whose row depends on `(t,v,w)` alone. It requires no
velocity density. Its finite reset, common killed velocity continuation,
opposite tubes and terminal-measure trimming are not new claims here.

Unlike comparison with the constant midpoint row, the comparison below
charges only position variation. Its exact cost vanishes for every
position-independent row, including the lacunary velocity rows in LSC32,
blob `8d851f5713b2dc7271bb23568cb0eed809e72a0d`. The restriction below is
still substantial: the present full-path square estimate needs
`0<sigma<2/3`.

Fix throughout

    0<sigma<2/3,   sigma<kappa<1-sigma/2,
    eta=2-2kappa-sigma>0,
    0<theta<min(sigma,eta),
    epsilon>0, delta>0, b>0, S<infinity,
    A_Q=b+S^2/(2delta),   m=(Lambda+lambda)/2.

All metric and selector parameters are fixed before native classical and
small-power limits. Constants denoted C_Q may also depend on these fixed
parameters, dimension, ellipticity, kappa and theta, but not on the native
exponent, classical approximation index, or height H>=1. Put

    a_w=delta_w^2 U,
    q_U=m-(Lambda/2)a_w/sqrt(a_w^2+epsilon^2 min(|w|^kappa,1)^2),
    qbar_H=m+zeta_H(U)(q_U-m),                         (SFL1)

where `0<=zeta_H<=1`, `zeta_H=1` on `[0,H]`, `zeta_H=0` on
`[H+1,infinity)`, and its Lipschitz constant is bounded independently of H.
Both rows remain between `lambda/2` and `Lambda+lambda/2`.

## 2. A full spatial square modulus, including large marks

For every same-time, same-velocity pair z=(x,v), z'=(x+xi,v),

    int |qbar_H(t,z',w)-qbar_H(t,z,w)|^2 nu(dw)
       <= C_Q(1+H) min(1,|xi|^theta),                  (SFL2)

where `nu(dw)=|w|^(-d-sigma)dw` and the integral is over ALL marks.
Consequently (SFL2) also bounds both the square-root difference integral
and either directional relative-entropy rate

    int [q log(q/q')-q+q'] nu(dw),                    (SFL3)

up to a fixed bounded-contrast constant.

Here is the complete estimate. If `|xi|<=1` and at least one cutoff in
(SFL1) is nonzero, the global metric Lipschitz bound for sqrt(U) gives

    U(z), U(z') <= C_Q(1+H).

If both cutoffs vanish, the row difference is zero. For `r=|w|<=1`,
FSR6 and the same bound at the displaced center give

    |qbar_H(z',w)-qbar_H(z,w)|
          <= C_Q sqrt(1+H) r^(1-kappa).                (SFL4)

The derivative of `a/sqrt(a^2+s^2)` is bounded by `1/s`. FSR7, with
its explicit square-root bound, and

    |zeta_H(U(z'))-zeta_H(U(z))|
                         <= C_Q sqrt(1+H)|xi|

therefore give, also for `r<=1`,

    |qbar_H(z',w)-qbar_H(z,w)|
          <= C_Q sqrt(1+H)|xi| r^(-kappa).             (SFL5)

For the cutoff-product term in (SFL5), use boundedness of `q_U-m`,
then `1<=r^(-kappa)`; no extra factor H is introduced. Combining
(SFL4)-(SFL5) and splitting at `r=|xi|` proves

    int_(|w|<=1) |qbar_H(z',w)-qbar_H(z,w)|^2 nu(dw)
                    <= C_Q(1+H)|xi|^eta.              (SFL6)

Indeed the inner radial powers are `r^(1-2kappa-sigma)` below |xi|
and `|xi|^2 r^(-1-2kappa-sigma)` above it. Their integrals are bounded
by a constant times `|xi|^(2-2kappa-sigma)`. If the two constants in
(SFL4)-(SFL5) differ, splitting at their fixed-ratio multiple of |xi|
gives the same conclusion, including when that splitting point exceeds 1.

Large receivers cannot be omitted. The global square-root Lipschitz
bound yields, for all r>=1,

    |a_w(z')-a_w(z)|
       <= C_Q sqrt(1+H)|xi|(1+r),

because each received square root is bounded by
`sqrt(U(z))+sqrt(A_Q)r`, and its displacement by xi is at most
`|xi|/sqrt(2delta)`. The selector regularizer is epsilon in this region.
Using boundedness of the row and the cutoff-product estimate,

    |qbar_H(z',w)-qbar_H(z,w)|
       <= C_Q min(1,sqrt(1+H)|xi|(1+r)).                (SFL7)

Radial integration from 1 to infinity, split where the second argument
of the minimum reaches 1, gives

    int_(|w|>1) |qbar_H(z',w)-qbar_H(z,w)|^2 nu(dw)
       <= C_Q min(1,(sqrt(1+H)|xi|)^sigma)
       <= C_Q(1+H)|xi|^theta.                         (SFL8)

The last inequality uses theta<sigma, sigma<2 and |xi|<=1. For
|xi|>1, bound the difference by the sum of the two midpoint differences.
FSR11 gives a bound C_Q(1+H) for their full square integrals. This proves
(SFL2). Ellipticity proves (SFL3) by the scalar inequalities for rates
in one fixed compact subinterval of `(0,infinity)`.

## 3. Freeze position along the entrance ballistic path

Start at deterministic time s and phase `(x0,v0)`, and let `0<h<=1`.
Let P be the global kinetic law with row qbar_H. Define Q to be the
kinetic law with the position-independent velocity row

    q_ref(t,v,w)=qbar_H(t,x0+(t-s)v0,v,w),
                            s<=t<=s+h.                (SFL9)

These are actual full-tail laws, not formal generators. FSR section 5
constructs each by a positive, mean-one marked likelihood from the
constant midpoint stable kinetic law. The deterministic full square
action to that midpoint is bounded by C_Q(1+H), everywhere. Its reverse
likelihood gives weak uniqueness, so the reference admits the consistent
time-inhomogeneous strong Markov family required by NDF. The deterministic
reference path in (SFL9) is kept fixed when that family is restarted.
Bounded ratios and the same action also give the direct likelihood
between P and Q. Increment evenness cancels every truncated drift; X'=V
is unchanged.

For `u=t-s`, put

    D_u=X_(s+u)-x0-u v0=int_0^u (V_(s+r)-v0)dr.

The upper-row maximal estimate, integrated with theta<sigma, gives

    E_P |D_u|^theta
       <= u^theta E_P sup_(r<=u)|V_(s+r)-v0|^theta
       <= C u^[theta(1+1/sigma)].                    (SFL10)

The conditional intensity formula for relative entropy, first on finite
annuli and then by the full square-action limit, together with (SFL2),
now proves

    KL(P||Q)
       <= C_Q(1+H) h^[1+theta(1+1/sigma)].             (SFL11)

Pinsker's inequality gives the complete path-space estimate

    ||P-Q||_TV <= C_Q sqrt(1+H) h^rho,
    rho=[1+theta(1+1/sigma)]/2.                        (SFL12)

Here total variation is the norm on finite signed measures; a different
normalization changes only C_Q. Formula (SFL11) charges the actual
spatial path deviation D_u, and not `q_ref-m`. For a truly x-independent
qbar_H it has exact cost zero, even if the convenient bound on its right
is nonzero.

## 4. Last-block comparison for the original actual source law

Let the original actual UGL law use q_U until its honest original-domain
exit tau, then use midpoint continuation from the literal exit phase.
Assume its conditional source estimate has deterministic rate a>=0 and
entrance mean at most b0, so for every `t<=T`,

    E U(t wedge tau,Z_(t wedge tau)) <= B_t:=b0+a t.

Only this displayed consequence and its conditional/optional-stop
version are needed here. Define `e_dom(t)=P(tau<=t)`. Fix `0<h<=min(t,1)`
and set s=t-h. On each live history at time s, start the qbar_H law
from the actual current phase, and then its frozen reference (SFL9).
On histories already past tau, take the actual midpoint continuation
itself as reference. These choices form measurable probability kernels;
one can use the explicit likelihood construction from the stable kernel.

The actual q_U law and the qbar_H law agree until the first height exit
`U>=H` or original-domain exit. This assertion uses stopped uniqueness
from the bounded-action qbar_H realization, not uniqueness of a generic
UGL martingale problem. Couple their stopped pieces identically and
paste their respective full continuations afterward. Optional sampling
of the actual class-D source supermartingale, keeping its nonnegative
cost, gives

    P(a height >=H is reached during [s,t] before tau)
                         <= B_t/H.                    (SFL13)

The event that the initial time-s height is already >=H is included.
One proves (SFL13) by stopping at the first such height or tau or t;
on the height event the literal stopped U is at least H. Jump overshoots
are retained. No conditioning by a rare tag probability is performed.

Let mu_t be the actual spatial marginal, and let nu_(t,h,H) be the
mixture of the frozen spatial reference marginals just described.
Then (SFL12), the stopped coupling, and projection to position yield

    ||mu_t-nu_(t,h,H)||_TV
       <= C[e_dom(t)+B_t/H+C_Q sqrt(1+H) h^rho].        (SFL14)

For native limits with honest-domain exhaustion `e_dom(t)->0`, this
bound is uniform in the classical and small-power indices at fixed
metric whenever B_t is uniformly bounded. ZBU gives `B_t<=C t+o_j(1)`
with j sent to infinity first at fixed native exponent. The original
all-contact geometry and growth/exhaustion verification remain necessary;
(SFL14) does not replace them.

## 5. A uniform spatial translation modulus for the reference mixture

Put `k=(1+sigma)/sigma` and choose `0<beta<sigma`. For every reference
component of elapsed time h, NDF and the maximal estimate give a spatial
density p, with deterministic center `c=x0+h v0`, such that

    ||grad p||_infinity <= C h^[-(d+1)k],
    int |x-c|^beta p(x)dx <= C h^(beta k).             (SFL15)

The constants in (SFL15) are structural; they do not depend on H, the
metric or the particular frozen row. The same conclusions hold for a
midpoint reference component.

Let `b_sp=beta/(d+beta)`. Splitting the L1 norm of `p(.+xi)-p` at
`|x-c|=h^k R`, using the derivative bound on that ball and the moment
bound on its complement, gives for `|xi|<=h^k` and `R>=2`,

    ||p(.+xi)-p||_1
            <= C[|xi|h^(-k) R^d+R^(-beta)].

Take `R` equal to a fixed multiple of
`(|xi|h^(-k))^[-1/(d+beta)]`. For larger xi use the bound 2. The
result, unchanged by arbitrary mixtures of the different centers, is

    ||tau_xi nu_(t,h,H)-nu_(t,h,H)||_TV
       <= C min(1,(|xi|h^(-k))^b_sp).                 (SFL16)

The velocity laws may be singular. No velocity or phase density appears
in this argument. Only the spatial Fourier theorem is used.

## 6. Spatial density and a positive L1 Besov exponent in native limits

Assume a sequence of the actual native laws has uniformly bounded B_t,
tight spatial marginals, `e_dom(t)->0`, and the same fixed metric and
selector parameters. Let mu_t be any weak limit at a deterministic t>0.
For each fixed h,H, (SFL14)-(SFL16) and lower semicontinuity of the signed
measure TV norm under weak convergence imply

    ||tau_xi mu_t-mu_t||_TV
       <= C[B_t/H+C_Q sqrt(1+H)h^rho
                    +min(1,(|xi|h^(-k))^b_sp)].        (SFL17)

Here B_t can be replaced by a common upper bound for the sequence.
Choose `H=h^(-2rho/3)`, for h<=1. With

    a_sp=2rho/3=[1+theta(1+1/sigma)]/3>0,

(SFL17) becomes

    ||tau_xi mu_t-mu_t||_TV
       <= C_(Q,B_t)[h^a_sp+(|xi|h^(-k))^b_sp].         (SFL18)

For sufficiently small |xi|, choose
`h=|xi|^[b_sp/(a_sp+k b_sp)]`, which also satisfies h<=t. Then

    ||tau_xi mu_t-mu_t||_TV <= C_(Q,B_t,t)|xi|^gamma,
    gamma=a_sp b_sp/(a_sp+k b_sp)>0.                  (SFL19)

This entails absolute continuity: convolution by a smooth approximate
identity changes mu_t by at most the averaged translation modulus, which
tends to zero in TV. A TV limit of absolutely continuous finite measures
is absolutely continuous. Writing its density f_t, (SFL19) says precisely
that f_t has bounded `B^gamma_(1,infinity)` translation seminorm. This
last claim uses that seminorm as its definition, and needs no embedding
theorem. Initial positions and velocities need only have the tightness
needed for the displayed weak limit; their possibly different reference
centers were already handled component by component in Section 5.

This is a statement for the native compatible-envelope law at fixed
metric, with the source and exhaustion hypotheses stated above. It is
not an original-equation regularity theorem for arbitrary measurable
rows. In particular AVS's singular velocity/phase laws do not contradict
it: only the position marginal is controlled.

## 7. What the estimates still do not settle

The spatial exponent in (SFL19) does not make f_t continuous in arbitrary
dimension. Two absolutely continuous spatial populations, even with
positive L1 Besov exponents and full topological support, need not have
a quantitative common component supplied by these estimates. The exact
native source after fixing the metric also retains only a constant
accuracy active color, not an immutable zero-error tag. One therefore
cannot plug (SFL19) directly into the original exact-tag contradiction.

The more precise optimization of the first two terms in (SFL14), when
`B_t/h^rho>=1`, gives an error of size

    C_Q B_t^(1/3) h^(2rho/3),                         (SFL20)

with height of size `(B_t/h^rho)^(2/3)`. If that ratio is smaller than
one, H=1 gives instead `C_Q(B_t+h^rho)`. These are whole-law additive
errors. At unit spatial anchor separation, a short-time common mass can
be as small as the rare ballistic-flight scale `T^(1+sigma)`; no estimate
here shows that (SFL20), with `B_T=O(T)`, is smaller than that mass. The
metric constants also worsen under the sharpening required for color
retention. Neither issue can be hidden in a bare positivity statement.

For sigma>=2/3, the simultaneous conditions `kappa>sigma` and
`2(1-kappa)>sigma` are unavailable. The two pointwise estimates used
above then do not give the unweighted full square action needed for
(SFL11). FSR9's weighted operator modulus remains valid more broadly,
but it is not a path-space TV estimate. A separate source-preserving
own-law freezing argument under development by `/root/receiving` is a
different statement and is not assumed here.

The next quantitative question is whether the original paired source
reserve pays spatial variation on actual rare communication channels,
or whether such a channel can be compared with relative rather than
whole-law additive loss. No such estimate is proved in this note.
