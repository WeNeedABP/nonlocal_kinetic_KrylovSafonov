# FCM35-R — Reconstructed forecast conditional matrix estimate

20 November 2026. Author: /root/duality_alternative.
**Recovery successor, written after the execution environment became unavailable
at approximately 18:18 UTC.** The mathematics below reconstructs the previously
written and reviewed FCM35 core. These are NEW bytes; they are not claimed to
match the unavailable original v2 blob
`3bbae474aa31118350eb82bab14d6a7631ef307d`.
The old v2 was audited in
`480bf828f5bf5cd5c22201ec9ff4cef3680757f9`.
A fresh scoped review of this reconstruction is requested.

This successor preserves the pointwise full bounded-mark operator, its exact
matrix/source pairing, the clock, and the corrected Student posterior example.
It makes no independent existence claim for a variational law, no unpriced
Slater claim, and no full-tail quadratic moment claim. The target remains open.

## F1. Original bounded-mark row and forecast coordinates

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, a mark bound R>0 and terminal
time T. Put beta=2-sigma and nu(dw)=|w|^(-d-sigma)dw. At each source the
actual bounded-mark generator is

    L_k f = (1/2) integral_(|w|<R)
                      [f(v+w)+f(v-w)-2f(v)] k(w)nu(dw),
    lambda<=k(w)=k(-w)<=Lambda.                       (F1)

The row may depend measurably on all source and history parameters.
No receiver row is substituted.

Relative to a center (x_c,v_c), set

    tau=T-t,    u=v-v_c,
    xi=(x-x_c)+tau(v-v_c),
    E0=diag(0,I_d),
    J(u)=(1,u) tensor (1,u).                          (F2)

When atom and center follow their kinetic drifts, their two-particle
material derivative annihilates xi and u. A common velocity jump also
leaves them unchanged. A residual jump at the atom sends
(u,xi) to (u+w,xi+tau w).

For e>0 use the probability Student density

    K_e(y-xi)=c_(d,sigma) e^(-d)
       [1+|(y-xi)/e|^2]^(-(d+sigma)/2).               (F3)

Let a=tau/e and r=min(R,1/a), with r=R if a=0. There are structural
constants B_*>0,D_*<infinity for which

    b(t)=B_* r^(2-sigma),
    d(t)=D_* a^2 r^(2-sigma)                         (F4)

have the properties below. D_* can be enlarged once to cover all inequalities.

## F2. Scalar full bounded-mark comparison

The actual source kernel satisfies

    |L_k K_e(y-xi)| <= d(t) K_e(y-xi).                (F5)

For |w|<=r, the dimensionless shift has length a|w|<=1. The bounded
logarithmic derivatives of the Student density give a paired second
difference bounded by C a^2|w|^2 K_e. Integrating gives the right side
of F5 on this region.

If r=R there is no remaining region. Otherwise r=1/a. On |w|>r the
negative part is bounded by the original source value times the finite
mark rate C r^(-sigma)=C a^sigma. For the positive receiving part,
rescale w to a w. The polynomial density
rho(z)=c(1+|z|^2)^(-(d+sigma)/2) obeys

    integral_(|w|>1) rho(z-w)|w|^(-d-sigma)dw <= C rho(z).

Indeed |w|^(-d-sigma)1_(|w|>1)<=C rho(w), and rho*rho<=C rho:
split according to |w|>=|z|/2 or |z-w|>=|z|/2 and integrate the
other probability factor. This proves the same a^sigma bound for
all remaining receiving values, even for an arbitrary even row k.
Since a^2r^(2-sigma)=a^sigma in this case, F5 follows.

## F3. Positive quadratic matrix estimate

The precise matrix inequality is

    L_k [K_e J(u)] >= b(t)K_e E0-d(t)K_e J(u)          (F6)

in the positive-semidefinite order.

To verify it, test against an arbitrary vector (p,l) in R x R^d
and write P=p+l dot u. For one paired mark,

    delta_w^2(K P^2)
      =P^2 delta_w^2 K
       +2P(l dot w)(K_+-K_-)
       +(l dot w)^2(K_++K_-).

On |w|<=r, the two shifted kernels are comparable to K and
|K_+-K_-|<=C a|w|K. Young's inequality absorbs a fixed part of the
cross term into the last positive square and leaves
C a^2|w|^2 K P^2. The original lower row and the angular identity
integral ww^T nu = c r^(2-sigma)I supply b K|l|^2.
The P^2 second difference is bounded below by the same negative
d K P^2.

On |w|>r, if present, keep the receiving squares nonnegative and
bound the entire pair below by -2KP^2. Its rate is C r^(-sigma),
again equal to C a^sigma. This proves F6 with ALL marks up to R
retained; no term involving the receiving value of P is discarded
with the wrong sign.

## F4. Subtracting a conditional covariance floor

Let c(t)>=0 be absolutely continuous and define

    K_e [J(u)-c(t)E0].

Combining F5, F6, and the exact material invariance gives

    (D_two+L_k){K_e[J-cE0]}
      >= [b-2dc-c']K_e E0-d K_e[J-cE0].              (F7)

The factor TWO multiplying dc is essential. One dc comes from writing
J=(J-cE0)+cE0 in F6; the other comes from
-c L_k K_e>=-c d K_e. The hypothesis c>=0 is needed for that sign.

For a genuine probability source mu, define, at a fixed output y,

    m_y=integral K_e dmu,
    Q_y=integral K_e J(u)dmu,
    G_y=Q_y-c m_y E0.                                (F8)

Whenever this source has the exact corresponding complete current,
integration of F7 gives its matrix evolution inequality. The actual-current
version and its conditional interpretation are stated separately in FQR35-R.
A full stable RTM residual does not become a bounded-mark current merely
by having finite moment targets.

## F5. Exact dual penalty pairing

The following algebra is useful in variational source calculations.
Let rho>0 and M_y=rho(-G_y)_+, where the negative part is defined
spectrally. Then

    M_y>=0,     M_y:G_y= -||M_y||_F^2/rho.

Pairing the integrated F7 with -M_y gives

    -M_y:(matrix source)
       <=[c'-b+2dc] m_y tr(M_y E0)
                         -d ||M_y||_F^2/rho.         (F9)

The same holds after integration over y when the integrals are finite.
It is the differential of the convex penalty
(rho/2)||(-G)_+||_F^2 along a genuine finite-variation matrix current.
It is also the frozen dual pairing in a compatible contact calculation.
It does not permit dropping a positive finite-jump remainder of that
convex penalty on an unrelated jump process.

Choose c as the nonnegative solution

    c'+2dc=b/2,        c(0)=0.                        (F10)

The displayed source pairing is then nonpositive, with the additional
negative term -(b/2)m_y tr(M_y E0). No positive regularization source
price or dual-norm multiplier has been hidden. Any application that
constructs a law or asserts pointwise feasibility still needs its own
actual complete-current or variational construction.

## F6. Honest scales of the clock

The exact endpoint formula is

    c(T)=(1/2) integral_0^T b(s)
                     exp[-2 integral_s^T d(r)dr] ds. (F11)

At fixed T,R>0 and e decreasing to zero, its order is

    c(T) comparable to e^(2/(1+sigma)),      sigma>1,
    c(T) comparable to e log(1/e),           sigma=1,
    c(T) comparable to e R^(1-sigma),        sigma<1. (F12)

Constants depend on the fixed data and geometry. To check this, use
remaining age tau=T-s. For tau>=e/R,

    b=B_* e^(2-sigma) tau^(-(2-sigma)),
    d=D_* e^(-sigma) tau^sigma.

For tau<=e/R, b=B_*R^(2-sigma) and
d=D_*R^(2-sigma)tau^2/e^2. The damping becomes substantial at
tau comparable to e^(sigma/(1+sigma)). Integrating b up to that
scale gives the three alternatives: upper endpoint dominance when
2-sigma<1, a logarithm at equality, and lower endpoint dominance
when 2-sigma>1. The exponentially damped remainder has the same
or a smaller order. Every alternative tends to zero.

At the natural short scale Delta=epsilon^sigma,
e=epsilon^(1+sigma), with 2epsilon<R, one instead has

    integral_0^Delta d <= C,       c(Delta)>=c_*epsilon^2. (F13)

This follows directly from r>=epsilon on that interval and F11.
It is an observed scale-dependent velocity covariance reserve, not
a positive limiting covariance at an exact spatial point.

## F7. Corrected Student conditional variance example

The tail of F3 matters. In d=1, take a prior with x=0 and velocity
uniform on [-1,1], and observe y=0 with forecast tau v. Put
r=e/tau. The conditional velocity density is proportional to

    [1+(v/r)^2]^(-(1+sigma)/2) 1_(|v|<=1).

Its normalizing integral is comparable to r, whereas its unnormalized
second moment is comparable to r^(1+sigma) for every 0<sigma<2.
Thus its variance is comparable to r^sigma, not r^2.
The typical central width is r, but the second moment is dominated
by the stable tail. This was the substantive correction in the
unavailable original v2 and is retained here.

## F8. Scope

The estimates use the ORIGINAL bounded-mark row, are valid in every
dimension and stable order, and require no source differentiability.
The source/matrix signs, nonnegative c, full interval of bounded marks,
and current carrier are explicit.

They do not give a full stable quadratic test without an additional
tail argument, a Slater witness on a different native carrier,
absolute continuity, a scale-independent conditional covariance,
or the unrestricted Holder estimate. The next mathematical use is
the actual conditional current in FQR35-R, or a separately justified
source-preserving variational implementation of F9.
