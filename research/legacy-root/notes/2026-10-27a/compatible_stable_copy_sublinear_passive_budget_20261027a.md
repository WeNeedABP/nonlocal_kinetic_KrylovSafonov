# A compatible unrevealed stable phase copy has a sublinear passive budget

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete auxiliary candidate, author checked; independent review
requested. The copied observation is NEW. The theorem does not apply to
the revealed Gaussian-clock observation of RGI/ROR/PSR. The final section
retains the actual-law endpoint/balance obligation.

UCP (`unrevealed_cauchy_posterior_budget_20261027a.md`,
`a78c153208a8d2f24b7ae332b53c95142bdf8033`) motivated the paired-current
estimate. All ingredients needed here are proved below. In particular
no comparability or regularity of the hidden prior is assumed.

## SCP1. A stable copy whose two relevant derivatives are positive

Fix 0<sigma<2. Choose a smooth positive a:R->(0,infinity) such that

    a is constant on [0,1],
    a'(r)>0 for r<0 and a'(r)<0 for r>1,
    a(r)=|r|^(-2-sigma) for |r|>=4.

Smooth monotone interpolation supplies such a profile after choosing
its plateau height sufficiently large. All constants below may depend
on this one fixed profile, which in turn depends only on sigma.

On one (x,v) plane define a symmetric stable Levy density

    n_h(x,v)=|v|^(-2-sigma) a(x/(h v)),       h>0.          (SCP1.1)

Its value on v=0 is given by the continuous extension
h^(2+sigma)|x|^(-2-sigma), away from the origin. Symmetry means
n_h(-x,-v)=n_h(x,v). The density n_1 is smooth away from zero and is
bounded above and below by positive multiples of |(x,v)|^(-2-sigma).
It is homogeneous of degree -2-sigma.

Writing r=x/(hv), direct differentiation gives

    partial_h n_h=|v|^(-2-sigma)[-r a'(r)]/h >=0,
    (partial_h+v partial_x)n_h
                   =|v|^(-2-sigma)[(1-r)a'(r)]/h >=0.    (SCP1.2)

The inequalities hold also distributionally across v=0, where the
smooth extension agrees. The flat interval [0,1] is essential: it
permits both signs simultaneously.

Let k_h be the centered stable probability density with Levy measure
n_h dx dv. Stable scaling gives

    G_h =_law h^(1/sigma)(h G_1^x,G_1^v),
    k_h(x,v)=h^(-1-2/sigma)
                   k_1(x/h^(1+1/sigma),v/h^(1/sigma)).  (SCP1.3)

For general d use independent copies in each coordinate plane
(x_i,v_i). Write the resulting 2d-dimensional density again as k_h.
Its Levy measure is the sum of the d plane measures, and its density
is the product of the d plane densities. This product construction
preserves the kinetic scaling and both positivity assertions.

For 0<g<h, the Levy measure n_h-n_g is nonnegative. Thus

    k_h=k_g*b_(g,h),                                    (SCP1.4)

where b_(g,h) is the independent-increment density of a genuine
convolution channel. In particular a hidden prior convolved with k_h
loses quadratic posterior information monotonically in h.

There is also a positive kinetic generator. Let R_h be the symmetric
Levy measure with plane densities (partial_h+v partial_x)n_h. Fourier
transformation, or differentiation of the Levy exponent, gives

    partial_h k_h+v dot grad_x k_h=L_(R_h) k_h.           (SCP1.5)

Here the v in the transport term is the NOISE velocity. The sign can
be reversed by reflecting x if a backward-process convention is used.
The generator R_h is nonnegative; it need not be an original physical
velocity kernel.

## SCP2. Polynomial likelihood ratios and band score moments

Two elementary facts about the copy are needed. Put

    r_h=h^(1/sigma),       M=d(2+sigma).

For every vertical increment w in R^d and every phase z,

    k_h(z+(0,w))/k_h(z)
                         <=C(1+|w|/r_h)^M,
    |grad_v log k_h(z)|<=C/r_h.                          (SCP2.1)

The same inequalities hold for k_h convolved with ANY probability
measure. Also, if b_h=b_(h/2,h), its velocity score satisfies

    integral b_h(z)|grad_v log b_h(z)|^4 dz<=C r_h^(-4).
                                                               (SCP2.2)

Here is a proof including the absence of a prior-density assumption.

### Total-copy density and relative derivatives

In one coordinate plane, n_1 is a smooth uniformly elliptic stable
density. Split it into a smooth finite large-jump density n_big and
a remaining small-jump measure, using a radial cutoff which is zero
on |z|<=1 and one on |z|>=2. The characteristic function of the small-
jump component and all its derivatives decay faster than any inverse
power. Indeed its exponent is bounded below by c|xi|^sigma at large
|xi|, while differentiation of the bounded-jump exponent produces
only polynomial factors. Its probability density g is therefore
Schwartz, with all derivatives Schwartz as well.

Set b(z)=(1+|z|)^(-2-sigma). The elementary split of a convolution
integral according to |y|>=|z|/2 or |z-y|>=|z|/2 gives b*b<=C b.
Since n_big<=C b, the compound-Poisson series has the form
e^(-lambda)delta_0+r(z)dz with r<=C b. Convolution with g yields

    |D^j k_1(z)|<=C_j b(z),       j=0,1,2.

The one-large-jump term and positive mass of g in a fixed ball give
k_1(z)>=c b(z) outside a sufficiently large ball. On a compact ball,
the two-large-jump convolution is bounded below by a positive constant:
integrate its two large increments in opposite fixed balls far from
the origin. Convolution with a bounded-ball portion of g retains this
lower bound. Thus

    c b<=k_1<=C b,        |D^j k_1|<=C_j k_1, j=1,2.     (SCP2.3)

These estimates, the product construction, and scaling prove (SCP2.1).
For example each coordinate-plane vertical likelihood ratio is at
most C(1+|w_i|/r_h)^(2+sigma), and their product is bounded by the
displayed power M. Convolution preserves an inequality that holds
pointwise for each translated likelihood.

### Band score moments without a global band likelihood ratio

The band measure n_1-n_(1/2) is a symmetric stable measure. Its angular
measure has positive mass on two small cones with linearly independent
directions: one can choose x/v<0 and one x/v>1. It may vanish on an
angular region. We do NOT assert that its density has the full lower
bound (SCP2.3).

Represent this stable law as a Gaussian mixture. A Poisson measure of
positive rank-one matrices q theta theta^T, with intensity proportional
to q^(-1-sigma/2)dq times its angular measure, has sum C. Conditional
on C take a centered Gaussian with covariance 2C. Its characteristic
function has exactly the stable exponent of the band, after choosing
the harmless fixed normalization of the Poisson intensity.

The smallest eigenvalue of C has every negative moment. To see this,
retain two disjoint sufficiently narrow angular cones around linearly
independent directions. Let S_1,S_2 be their total q masses. Each is a
positive stable variable of index sigma/2, with Laplace transform
exp(-c_i s^(sigma/2)). For every unit vector e, at least one of these
cones has |e dot theta| bounded below uniformly. Hence

    lambda_min(C)>=c min(S_1,S_2).

For every p>0, the identity
S^(-p)=Gamma(p)^(-1) integral_0^infinity s^(p-1)e^(-sS)ds
shows E S_i^(-p)<infinity. This proves the assertion about C.

The score of a Gaussian mixture is the conditional mean of its
Gaussian score given the output. Jensen therefore gives

    integral b_1 |grad log b_1|^4
       <=E |(2C)^(-1/2) Z|^4<infinity,

where Z is a standard Gaussian independent of C. The inverse moments
just proved make the expectation finite. Independent coordinate planes
and the anisotropic scaling give (SCP2.2). This argument only needs an
integrated score moment; it does not assume a bounded pointwise score
for the band density.

## SCP3. Arbitrary-prior posterior energy and a weighted gradient debit

Let P be ANY probability on a fixed compact phase set {|z|<=B}, B>=1,
and let its single-valued color F(z) lie in [0,1]. Put

    F_bar=E_P F,       V=E_P|F-F_bar|^2,
    p_h=P*k_h,        m_h=(P F)*k_h/p_h,
    E(h)=integral p_h |m_h-F_bar|^2,
    E_pre(h)=V-E(h),   e(h)=E(h/2)-E(h)>=0.              (SCP3.1)

The nonnegative e is an exact conditional-variance debit. To see its
weighted derivative consequence, let Y have the previous observation
law p_(h/2), set A=m_(h/2)(Y), add independent noise B_h with density
b_h, and set O=Y+B_h. Then

    E[A|O]=m_h(O),
    E|A-m_h(O)|^2=e(h),
    grad_v m_h(O)
      =E[(A-m_h(O)) grad_v log b_h(B_h)|O].              (SCP3.2)

Jensen, Cauchy--Schwarz, |A-m_h|<=1, and (SCP2.2) imply

\[
 \int p_h|\nabla_v m_h|^2
      \le C r_h^{-2} e(h)^{1/2}.                        \tag{SCP3.3}
\]

The score distribution in this calculation is the original independent
band-noise distribution after integration over O. No conditioning of
the hidden prior changes its fourth moment.

Assume now that F has a global equal-time kinetic Holder extension,
with 0<eta<=eta_0<min(1,sigma/2), such that

    |F(x,v)-F(y,w)|
       <=H (|v-w|+|x-y|^(1/(1+sigma)))^eta.              (SCP3.4)

Conditional mean optimality and the kinetic scaling of k_h give

    E_pre(h)<=min(V,C H^2 h^(2eta/sigma)).               (SCP3.5)

The moment constants are uniform over 0<eta<=eta_0: every required
velocity power is below sigma, and the spatial power is still smaller.
Consequently E(0+)=V. The compact-prior likelihood comparison in SCP6
gives E(infinity)=0. The monotone energy telescope thus has the exact
integral

    integral_0^infinity e(h)dh/h=(log 2)V.               (SCP3.6)

This follows by integrating E(h/2)-E(h) on a truncated logarithmic
interval, cancelling the interior, and passing to its two endpoints.

## SCP4. The original vertical current, including every current size

For each hidden phase z, Gaussian current size q>0 and direction
theta in S^(d-1), let T_(q,z,theta) be an odd increasing scalar map
with fixed derivative bounds 0<ell<=T'<=L. The map is jointly
measurable and may depend arbitrarily on z,q,theta. Observe O=Z+G_h
and then replace O by

    O_post=O+(0,theta T_(q,Z,theta)(B_q)),

where B_q is an independent centered Gaussian of variance q. Keep the
old posterior m_h and set

    T_(q,theta)(h)=E[2F(Z)(m_h(O_post)-m_h(O))
                            -(m_h(O_post)^2-m_h(O)^2)]. (SCP4.1)

Use the stable current measure nu(dq)=c q^(-1-sigma/2)dq and the usual
fixed spherical measure. Every current channel is included.

The pushed scalar density is even and bounded by

    g_q(j)=(ell sqrt(2pi q))^(-1) exp[-j^2/(2L^2q)].

After q and theta integration this envelope is a fixed multiple of
|w|^(-d-sigma)dw. The constants below absorb the normalization.

The paired identity UCP2.1 holds verbatim with phase output o and
vertical shift w. By (SCP2.1), the difference of any two shifted
likelihoods satisfies

    |k_h(o-z)-k_h(o+(0,w)-z)|
       <=C min(1,|w|/r_h)
                     [k_h(o-z)+k_h(o+(0,w)-z)].          (SCP4.2)

The proof of UCP2.3--5 therefore gives, for ANY symmetric current
restriction A=-A in velocity increments,

    integral nu(dq)dtheta |T_(q,theta,A)(h)|
       <=C[D_A(h)+sqrt(E_pre(h) I_A(h)D_A(h))],           (SCP4.3)

where

    D_A=integral p_h(o) integral_A
            |m_h(o+(0,w))-m_h(o)|^2 |w|^(-d-sigma)dw do,
    I_A=integral_A min(1,|w|^2/r_h^2)|w|^(-d-sigma)dw.

In particular I_A<=C r_h^(-sigma)=C/h. This estimate preserves the
absolute value before current-channel integration. It retains the
actual state-dependent map in the paired identity; only its Gaussian
upper envelope is used in the bound.

## SCP5. A small/large mark split produces a positive energy exponent

Let R>=1 and first restrict to |w|<=R r_h. The fundamental theorem of
calculus along the vertical segment, the polynomial likelihood ratio
in (SCP2.1), and (SCP3.3) give

    integral p_h(o)|m_h(o+(0,w))-m_h(o)|^2 do
       <=C (1+|w|/r_h)^M |w|^2 r_h^(-2) e(h)^(1/2).

Therefore, with K=M+2-sigma>0,

    D_(small)<=C h^(-1) R^K e(h)^(1/2).

Equation (SCP4.3), E_pre<=1 and e<=1 imply

    integral nu dtheta |T_small|
                            <=C h^(-1) R^K e(h)^(1/4).  (SCP5.1)

For large marks use the exact identity

    2F(m'-m)-(m'^2-m^2)=(F-m)^2-(F-m')^2.

The old residual has mean E_pre. Under a fixed vertical shift w the
new residual, after changing the output variable, has density
k_h(o-z-(0,w)); (SCP2.1) hence bounds its mean by
C(1+|w|/r_h)^M E_pre. It is also at most one. For

    gamma=sigma/(2M),       ell_0=sigma/2,

the inequality min(1,s)<=s^gamma gives

    integral nu dtheta |T_large|
                <=C h^(-1) E_pre(h)^gamma R^(-ell_0).    (SCP5.2)

All large marks, including overshoots of the hidden compact support,
remain in this estimate. No copied large-tail event has been removed.

Since e(h)<=E_pre(h)<=1 and gamma<1/4, the ratio
E_pre(h)^gamma/e(h)^(1/4) is at least one whenever e(h)>0. Choose

    R=[E_pre(h)^gamma/e(h)^(1/4)]^(1/(K+ell_0)).

Optimizing (SCP5.1)--(SCP5.2) proves

\[
 \int\nu(dq)d\theta\,|T_{q,\theta}(h)|
       \le {C\over h}\, e(h)^\vartheta
                               E_{\rm pre}(h)^A,        \tag{SCP5.3}
\]

where the structural positive exponents are

    vartheta=ell_0/[4(K+ell_0)]
              =sigma/[8(M+2-sigma/2)]>0,
    A=gamma K/(K+ell_0)>0.                              (SCP5.4)

If e(h)=0, let R tend to infinity in the two bounds; the current is
zero and (SCP5.3) remains valid. If E_pre=0, the same conclusion follows
already from the posterior residual identity. No division by zero is
needed.

## SCP6. Full horizon integral and compact-prior coarse control

Apply Holder's inequality with exponents 1/vartheta and
1/(1-vartheta) on 0<h<1. Equations (SCP3.5)--(SCP3.6) give

    integral_0^1 e(h)^vartheta E_pre(h)^A dh/h
      <=[(log 2)V]^vartheta
          [integral_0^1 E_pre(h)^(A/(1-vartheta))dh/h]
                                             ^(1-vartheta)
      <=C V^(A+vartheta)
          [(1+log_+(H/sqrt(V)))/eta]^(1-vartheta).        (SCP6.1)

The last step is the elementary integral of a positive power of
min(V,C H^2 h^(2eta/sigma)). Its constant depends on the fixed
exponents A,vartheta but not on eta.

For h>=1 the normalized displacement of a hidden phase point |z|<=B
in the unit-copy coordinates is at most C B h^(-1/sigma). For
h>=h_B, with h_B structural once B is fixed, the relative first and
second derivative bounds of k_1 imply uniformly in the observation

    ||m_h-F_bar||_infinity<=C B h^(-1/sigma)sqrt(V),
    ||grad_v m_h||_infinity
                            <=C B h^(-2/sigma)sqrt(V).  (SCP6.2)

The proof subtracts the likelihood at one fixed hidden origin inside
the centered numerator, then applies the relative derivative bounds
and E|F-F_bar|<=sqrt(V), exactly as in UCP4. This also proves
E(infinity)=0, as used in (SCP3.6).

Splitting the stable velocity difference integral at |w|=r_h yields

    D_(all)(h)<=C B^2 V h^(-1-2/sigma).

Using (SCP4.3) on all marks gives an integrable coarse bound

    integral_(h_B)^infinity dh integral nu dtheta |T|
                                                     <=C_B V.

The finite interval [1,h_B] is bounded directly by (SCP5.3), e,E_pre<=V
and its finite logarithmic length, at cost C_B V^(A+vartheta). This is
absorbed by the second term below, since eta<=1 and its logarithmic
numerator is at least one. Thus the complete conclusion is

\[
 \boxed{\quad
 \int_0^\infty dh\int_0^\infty\nu(dq)\int d\theta
       |T_{q,\theta}(h)|
 \le C_B\left\{V+V^{A+\vartheta}
       \left[{1+\log_+(H/\sqrt V)\over\eta}\right]^{1-\vartheta}
       \right\}.
 \quad}                                                \tag{SCP6.3}
\]

For V=0 every current is zero. For a uniformly bounded Holder seminorm
and a nondegenerate bounded color variance this is a strictly
SUBLINEAR inverse-exponent bound: its power is 1-vartheta<1.
It holds for every fixed compact phase prior, including atomic and
singular priors, for all d>=1 and 0<sigma<2. The copied noise is
unrevealed and was deliberately chosen to have polynomial tails.

## SCP7. Exact physical compatibility, and what has not yet been concluded

Let an actual forward kinetic process satisfy dX=V dt and have its
original increment-even velocity kernel. Suppose temporarily that an
attached bounded label is conserved along the path. Define the full
phase observation densities by convolving the actual joint law and
its label-weighted law with k_h. A direct differentiation, using
(SCP1.5), gives the linear identities

    (partial_t+partial_h+v dot grad_x)p
                          =C_K[p;actual hidden law]+L_(R_h)p,
    (partial_t+partial_h+v dot grad_x)q
                          =C_K[q;actual colored law]+L_(R_h)q.       (SCP7.1)

Here C_K is the TRUE hidden-state-dependent outgoing collision
current after convolution. It cannot be replaced by a generator
acting only on the observation state. The noise-velocity transport
in partial_h k_h cancels the difference between hidden and observed
velocity in the actual transport.

For smooth finite laws, the corresponding quadratic posterior
identity is

    (partial_t+partial_h) integral q^2/p
       =T_K(t,h)-integral p Gamma_(R_h)(q/p).             (SCP7.2)

The observed transport integrates to zero. This requires no first
noise-velocity moment: use cutoffs supported on |v|<=2N and
|x|<=2N^2, whose transport derivative is bounded by C/N, and then
let N increase. The last term is
nonpositive because R_h is a genuine symmetric Levy measure. At a
fixed physical time the first term is exactly the passive current
estimated in SCP4--6, provided that the hidden label is a Holder
function of the current phase state with the stated constants.

This note has NOT completed the actual-law entropy rectangle. The
needed interfaces include the original solution's nonconserved-label
source/energy terms, actual stopping and exit payoffs, all rectangle
boundaries, and the relation of the positive reference dissipation
to the endpoint information that the target requires. In particular,
discarding the reference term in (SCP7.2) without checking the direction
of the intended endpoint inequality can lose the very quantity one
needs. An arbitrary conserved initial label need not be a single-valued
Holder function of the current phase state, whereas the current
solution color is not exactly conserved. These are real obligations,
not conclusions of the frozen theorem.

The earlier RGI/ROR/PSR obstructions remain valid for their specified
REVEALED Gaussian-clock observation. They do not apply to the new k_h.
No full target resolution is asserted before the candidate and the
actual-law balance are independently audited.
