# Independent audit of actual bridge variation and signed Gaussian matrix transfer

Date: 20 November 2026. Reviewer: `/root/native_challenge`.

Reviewed the COMPLETE BVT34 source
`notes/duality_bridge_variation_and_signed_matrix_transfer.md`, exact
blob **6f0cae330332ad429858616e5c58915dd793af89**, and reread the complete
VSB34 version 2 source, exact **462a7f83638590d849d77dd1b12a590759237a51**.
The actual KW/germ source **9bfb5918afe47d56e99dd4c26581d91708f5ecf4**,
PSC34 **e9cf27c1c841f42c11944548da1f5a3c3dc57c2d**, and FFD34
**73931ea9295ced3453f43d54e14657756b0ed325** were read previously.
The strict-future independence and Palm chronology were separately
audited in `challenge_audit_strict_future_clock_rectangle.md`.

**Verdict: NO_GAP_FOUND in the stated common-carrier, common-matrix,
positive-floor transfer and its declared native diagonal.** The
remaining passive signed matrix is not signed or absorbed by this audit.

## 1. Maximal feature variation is paid by the original birth

Writing z=sqrt(F(v)/F(u)), the difference between the scalar Bregman
remainder and the squared root-feature difference is
`F(u)[2(z-1)+p(z^(-2/p)-1)]`, nonnegative by convexity. Since both
features are at most one, BVT3 follows with coefficient 4.

H_s=E[F(V)|F_s] is a martingale. Convexity makes F(U_s) a submartingale,
so K_s=H_s-F(U_s) is a nonnegative supermartingale bounded by one.
Jensen at the possibly nontrivial initial germ gives
`E K_0<=E F(V)-F(EV)<=D`. Thus Doob's L2 bound costs 16D for
H-F(u), while integrating the weak maximal tail of K costs 2D.
The squared triangle inequality gives exactly 36D in BVT4. This
proof includes the germ and uses no Markov or Brownian representation.

## 2. The complete signed matrix functional is compared, with moving tests

The common raw output r=K mu makes each normalized feature population
lie in [k,1]. The derivatives of sqrt(x_1/x_0)/2 are bounded by
C k^(-3/2). Hence BVT7 compares the ACTUAL optimal tests by a raw
conditional feature difference. The matrix remains the same bounded
latent tag A in both experiments.

The Gaussian Hessian contraction is bounded by
`A_*(|Xi|^2+tr Kappa)K`. The flux difference at a fixed test is
controlled by the exact second Gaussian moment and Cauchy--Schwarz.
For the test difference, Cauchy--Schwarz under r followed by conditional
Jensen uses the fourth Gaussian moment. In particular
`E(|Xi|^2+tr Kappa)^2<=6(tr Kappa)^2`. This proves BVT6 with the
displayed floor power and without differentiating any posterior matrix.
The same proof handles the mirror with A=I and its actual sign.

## 3. Original Palm and clock integration

The mirror gives exactly
`int_0^1 Q tr Kappa_s ds=d/(2b) log(1+Q/c0)`. Use BVT4 on the
incoming-parent conditional bridge BEFORE this fraction integration.
Cauchy--Schwarz in the original stable Q measure then requires only
`int log^2(1+Q/c0)nu_a(dQ)=C_a c0^(-a)`, which is finite at both
ends for 0<a<1. It does not require the stable clock's first moment.

In the strict-future SFC experiment the actual incoming birth B(t)
is independent of the separately sampled future covariance. The
negative clock moment E c0^(-a/2)<=C r^(-1/2) therefore gives BVT11.
The retained finite-floor bound is monotone in that floor. The age
integral is uniformly finite for delta<1/2, exactly as BVT12 states.

VSB4c bounds the once-paid original scalar birth by O(p), after j
is taken first and the actual opposite initial feature is retained.
Conditional disintegration places both arithmetic entrance and every
later bridge curvature inside that original birth. Thus using it in
BVT4 does not repeat an already age-weighted source.

## 4. Passive transfer and limitations

The second transfer, frozen-pre features to passive floored labels,
uses a Q-independent feature error. Its correct scalar integral is
the FIRST power of log(1+Q/c0), giving c0^(-a), and hence a real
age factor int w/r. It must not borrow the better r^(-1/2) factor
from the original-birth comparison.

On FFD's diagonal this factor grows only as a power of log L.
With k=L^(-zeta) and 3zeta<min(1,c_p), both the O(sqrt p) birth
error and sqrt(e_alpha) error vanish despite k^(-3/2). The added
label floor contributes only a vanishing fine-face square-root error
under the same polylogarithmic weight. True exits are removed first
at each fixed positive floor and finite classical parameter set.

A common bounded intrinsic multiplier can be absorbed into the raw
carrier, multiplying both its mass and squared feature error by at
most H_*. This checks section 4. It does not compare the multiplier's
own drift/current/entrance, or any unbounded coefficient-energy tag.

The result transfers the full signed Gaussian matrix and mirror action
between feature pairs on the SAME actual intermediate phase and latent
matrix. It does not replace that phase by an endpoint, replace a
Q-dependent observer by a fixed one, or prove positivity of the passive
action. Those restrictions are accurately retained in BVT's conclusion.
