# The source-paid current reaches full intercepts; the raw row term remains

Date: 20 November 2026. Author: `/root/native_challenge`.
Status: auxiliary interface and exact scope diagnostic. Independent review
requested. No new unrestricted Hölder range is claimed.

## 1. Exact sources and question

The complete sources read were:

- ASH29, `research/2026-11-18-morning-continuation/notes/root_all_dimension_small_order_original_holder.md`,
  Git blob `4cb588b3b00b872aac4c22cea02941683ebfabaa`;
- SCT34 v2, `notes/mollification_source_paid_carre_current_transfer.md`,
  Git blob `1d7ef4aedf913034ef121127d760a5788049864f`.

ASH29's broad first true mark creates a common reference cohort. Its
second-mark full-intercept comparison uses a Riesz potential exponent
gamma>d-1 to obtain the high-frequency bound
`int |mu_hat(xi)|^2 |xi|^(-1) dxi<infinity`. The universal Riesz
supermartingale supplying that bound has a small-order sign condition.
The question here is whether SCT34 pays this particular missing
interface at arbitrary order.

There is a positive answer for the genuine feature-change component:
its full intercept error is small directly in total variation. There is
no deduction here for the separate raw coloured-row term.

## 2. Exact full-intercept payment of the carré-current image

Use SCT34's ONE original law, bounded feature g, actual energy E_g,
mass bound M and physical horizon H. Let `C_g^X(t,x)` be the spatial
projection of the signed Duhamel current in SCT34 S3. Its estimate at
p=1 is

    ||C_g^X||_(L1((0,H) times R^d)) <=C H sqrt(M E_g).    (CI1)

For a time interval J contained in (0,H), and every full velocity
parameter c in R^d, form the signed intercept measure

    A_c^C(db)=(1/|J|) int_J C_g^X(t,b+t c) dt db.         (CI2)

This is the pushforward under `(t,x)->x-tc`, including every spatial
coordinate. The elementary contraction of total variation gives

    ||A_c^C||_TV <=(1/|J|) int_J ||C_g^X(t)||_1 dt
                 <=C (H/|J|) sqrt(M E_g),              (CI3)

uniformly in c and hence uniformly under every normalized receiver-shell
average. In ASH29, |J| is a fixed fraction of H. The further invertible
spatial scaling by HU changes no total variation norm. Thus the exact
feature-change component in its intercept comparison costs at most
`C sqrt(M E_g)`, with no transverse Riesz exponent or receiver-shell
radius loss.

For a genuine first-mark cohort of unnormalized mass m>0, retain its
actual source energy E_cohort before normalization. Normalizing that
cohort to mass one gives the corresponding error
`C sqrt(E_cohort/m)`. This is an explicit mass denominator. In a
fixed-cohort native limit where E_cohort/m tends to zero it vanishes;
no uniform assertion is made when m shrinks simultaneously.

The future event G used in ASH29 cannot be inserted inside SCT34's
original compensated source identity for free. Apply CI3 first to
the unrestricted original post-tag cohort. Removing a positive
bad-event subpopulation of mass at most epsilon from the COMPLETE
bounded-colour occupation then adds at most `||g||_infinity epsilon`
to its normalized ordinary-time intercept variation (at most epsilon
when 0<=g<=1). This is not an epsilon bound on changing the signed
component C_g itself. The removal is made from a positive complete
population after the original identity, not from a newly conditioned
clock or source law.

## 3. Why the displayed Besov/Lp estimate is not the missing Riesz bound

For d>=2 the high-frequency quantity in ASH29 is the H^(-1/2) square
of the spatial measure. Its sufficient Lebesgue exponent is

    p_*=2d/(d+1),                                      (CI4)

by the Riesz energy identity and the Hardy--Littlewood--Sobolev
inequality. Here that inequality can equivalently be used through
the usual Fourier/Sobolev duality at this fixed exponent; this is
only a comparison of the available exponents, not an external
theorem application establishing regularity of the original law.

SCT34 instead supplies, for `Q_X=d(1+1/sigma)`,

    1<=p<2Q_X/(2Q_X-1),
    beta_x=sigma/[2(1+sigma)]<1/2.                     (CI5)

The upper p endpoint in CI5 is below p_* for every d>=2 and finite
sigma>0. Indeed its being larger would require
`d>(d-1)Q_X`, impossible since Q_X>d and d>=2.

The same mismatch appears directly in the spatial translation
estimate. An L1-Besov bound of order beta_x yields dyadic Fourier
mass at most `C 2^(j(d-2 beta_x))`. Its contribution to the
H^(-1/2) square is therefore bounded by

    C 2^(j(d-1-2 beta_x)).                             (CI6)

Summability would require `2 beta_x>d-1`, which fails for d>=2.
This shows that this particular upper certificate does not give the
Riesz estimate. It is not an example showing the actual current lacks
that estimate.

Interpolating the corresponding Lp translation bounds does not change
the threshold. Their spatial order is

    beta_x(p)=[1/2-Q_X(1-1/p)]/(1+1/sigma)
              =beta_x-d+d/p.

After conversion from Lp to L2 the same index is
`beta_x(p)-d(1/p-1/2)=beta_x-d/2`. Thus no choice of p in the
displayed SCT34 scale reaches H^(-1/2) by this argument.

This does not diminish CI3: a small signed L1 occupation error can be
pushed directly through the intercept map without first proving a
Riesz energy bound for it. The Riesz issue concerns the remaining
positive population or residual, not the already controlled current.

## 4. The exact unestimated term

SCT34's original-law product identity, with constant reference
coefficient u, is

    mu_g=S_u^*mu_g(0)+S_u^*(b mu)+C_g+R_g,

where the even row residual is

    R_g(t,y)=(1/2) int_0^t E int g_r(q(r,omega,w)-u)
        delta^2_((t-r)w,w) p_(t-r)(y-Theta_(t-r)Z_r)
                                             nu(dw)dr. (CI7)

The genuine feature increment `delta_w g` is absent from CI7.
Source-paid energy regularizes C_g; it gives no estimate of
`g(q-u)` by itself. The drift source still retains its sign and all
true stop/exit contributions.

The following exact same-law calibration prevents silently replacing
CI7 by C_g. Choose any constant coefficients u>0 and a>0 with a!=u.
Let the original process be the constant-a stable kinetic law from
one fixed phase point, and choose g identically one. It has

    E_g=0,      b=0,      C_g=0,
    R_g(t)=p_t^a-p_t^u.                               (CI8)

The equality is the constant-semigroup Duhamel identity. At a velocity
frequency eta!=0 and zero spatial frequency its Fourier transform is

    exp(-a c_sigma t |eta|^sigma)
             -exp(-u c_sigma t |eta|^sigma) !=0.

Even the spatial projection is nonzero: at xi!=0 its transform is

    exp[-a c_sigma t^(1+sigma)|xi|^sigma/(1+sigma)]
             -exp[-u c_sigma t^(1+sigma)|xi|^sigma/(1+sigma)]. (CI9)

All rows are increment-even and genuinely stable-comparable; the
physical law has not been resampled. Thus no universal bound of the
form `||R_g||<=C sqrt(E_g)` follows from the SCT34 premises, even
before any difficult rough-coefficient example is considered.

This is a calibration of the proposed source-only replacement. It
does NOT refute a two-native-colour estimate using complementary
height information, and it is not a target counterexample. In CI8
the full actual density is smooth; its row residual is simply real
and cannot be set to zero on the strength of feature energy.

## 5. Next exact mathematical obligation

For an all-order extension of the ASH29 comparison through this route,
one must control the full-intercept pushforward of CI7, or prove a
signed two-colour cancellation that keeps it, after the genuinely
prepared first record. CI3 already pays the actual feature-change
piece and any separately finite source image. A conditional statement
that bounds CI7 by the new source reserve must use both actual native
height populations and their common original rows; a generic
one-colour energy estimate is ruled out by CI8--9.

An executable test is to insert the Hellinger/power-height first
variations into the COMPLETE CI7 pair before any absolute values,
then isolate only terms containing actual height increments for
SCT34 payment. The remaining height-frozen row covariance, if nonzero,
must remain in the signed transport/coarse ledger.
