# Flat logarithmic plateaus give the sharp linear contrast scale for this family

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete written classical construction and necessary contrast
asymptotic; independent audit requested. Abbreviation: FPL.

Replacing the sine by a fixed smooth periodic function with flat positive
and negative plateaus removes the thin receiver-alignment windows in HCP.
It gives a stronger actual exponent obstruction: at high ellipticity
contrast, any valid target exponent is at most a structural multiple of
lambda/Lambda. The complete family has matching necessary and sufficient
contrast order 1/p in every dimension. This is still not a fixed-tuple
counterexample to existence of some positive structural exponent.

## FPL1. Exact statement and the fixed-parameter quantifiers

Fix d>=1 and 0<sigma=2s<2, and put q=1+sigma. There are structural
constants p_0>0 and C_0>=1 such that, for every

    0<p<=p_0,       0<lambda<=Lambda,
    Lambda/lambda>=1+C_0/p,                                (FPL1)

there is a family f_r of bounded smooth stationary profiles, Borel
increment-even rows k_r in [lambda,Lambda], and actual forcings h_r
for the exact repository equation, satisfying

    sup_r [||f_r||_(L^infty(D))+||h_r||_(L^infty(Q))]
                                      <=C_(d,sigma)(1+lambda),

and violating every claimed uniform interior Euclidean C^alpha
estimate with alpha>p/q. The displayed data bound is also uniform in
p in the stated interval. The constants lambda,Lambda,p are fixed
before r decreases to zero.

Conversely, for this same fixed plateau shape and fixed p, bounded-
forcing realization of its full small-r family by **any** rows in
[lambda,Lambda] requires

    Lambda/lambda >= (D_(sigma,chi)/A_(sigma,chi)+o(1))/p
                                      as p decreases to zero, (FPL2)

where the strictly positive finite constants are explicit in FPL6.
Thus the necessary and sufficient contrast orders for this family are
both 1/p, in every d. The o(1) concerns the contrast function as p goes
to zero after its fixed-p family limit; it is not an exchange of those
limits in the PDE construction.

For sufficiently large K=Lambda/lambda, choosing p=C_0/(K-1) in the
sufficient construction proves the following restriction on any
successful theorem for the original unrestricted class:

    alpha(d,s,lambda,Lambda) <= C_0/[(1+sigma)(K-1)].         (FPL3)

In particular no exponent independent of ellipticity contrast can
work. The original question allows contrast dependence, so it remains
unresolved. FPL supplies an upper restriction, not a lower regularity
estimate or an optimal general exponent.

## FPL2. One fixed smooth periodic shape

Choose once a smooth odd function zeta:R->[−1,1], equal to 1 for
u>=1/sqrt(2), and equal to −1 for u<=−1/sqrt(2). It can be chosen
monotone between those values by integrating a fixed nonnegative smooth
bump and then centering and normalizing the integral. Define

    chi(tau)=zeta(cos(pi tau)).                              (FPL4)

Then chi is smooth and 2-periodic, |chi|<=1, and

    chi(tau+1)=-chi(tau),
    chi(tau)=+1 if dist(tau,2Z)<=1/4,
    chi(tau)=-1 if dist(tau,1+2Z)<=1/4.                      (FPL5)

All its derivative bounds are fixed numerical constants. The entire
shape is independent of p and r. Smoothness at the plateau edges
follows from the smooth constant extension of zeta.

We first work with lower coefficient one, and restore arbitrary lambda
by an exact spatial rescaling in FPL5. Choose fixed smooth cutoffs
chi_x,chi_v in [0,1], equal to one on B_(1/4) and supported in B_(1/2).
Set

    rho_r(X,v)=[|X|^2+(|v|^2+r^2)^q]^(1/(2q)),
    F_r(X,v)=rho_r(X,v)^p chi(log(1/rho_r(X,v)))
                                      chi_x(X)chi_v(v).     (FPL6)

Every r>0 gives a globally smooth bounded profile, compactly supported
in both variables. It is stationary in time and has its complete true
velocity exterior values. The radius is smooth because r>0.

Take p_0<=min(1,sigma/2). With rho=rho_r(X,v), its differential bounds
are

    |v|,r<=rho,  |X|<=rho^q,
    |D_v rho|<=1,  |D_v^2 rho|<=C_q/rho,
    |grad_X rho|<=C_q rho^(1-q).

The first two radial derivatives of u^p chi(log(1/u)) are bounded by
C u^(p-1), C u^(p-2), uniformly for 0<p<=p_0. Therefore, on a fixed
small core where the cutoffs are one,

    |v.grad_X F_r|+|L_1 F_r|<=C_(d,sigma) rho^(p-sigma).     (FPL7)

The stable-generator estimate is absolute: split at |w|=rho/8,
use the local Hessian on the small part, and use
`|F_r(X,v+-w)|<=(rho+|w|)^p` on the rest. Its tail integral costs
C/(sigma-p), uniformly bounded because p<=sigma/2. No cancellation
of a signed far tail is required. Cutoff derivatives outside the core
are bounded uniformly in p and r once that core is fixed.

## FPL3. Two fixed-width annuli retain all receiving and departure values

Fix R=128 and delta=1/16. At each departure radius rho, choose
L_+(rho),L_-(rho) in [R,e^2 R) such that

    log[1/(L_+rho)] in 2Z,
    log[1/(L_-rho)] in 1+2Z.

Such choices are given by an integer-part formula, hence are Borel.
Define the even full-angle annuli

    A_+={w: |log(|w|/(L_+rho))|<delta},
    A_-={w: |log(|w|/(L_-rho))|<delta}.                     (FPL8)

The centers may depend on the departure radius, but their relative
width and range are fixed independently of p and r.

Choose a structural epsilon>0 so small that, on

    Omega={rho_0(X,v)<epsilon},       0<r<epsilon/4,

both actual receivers for every mark in A_+ or A_- lie in B_(1/4)
in velocity and X lies in B_(1/4). This is possible with epsilon
independent of p: rho_r<=rho_0+r<=5epsilon/4, and all marks have
magnitude at most e^(2+delta) R rho.

For |w|=L rho the exact receiving radii rho_+=rho_r(X,v+w) and
rho_-=rho_r(X,v-w) satisfy

    (L-1)rho<=rho_+,rho_-<=(L+3)rho.

This follows from |v|,r,|X|^(1/q)<=rho and the triangle inequality
for the radius. Thus their logarithmic phase error relative to the
chosen plateau center is at most

    delta+8/R=1/8<1/4.                                    (FPL9)

Both receiving values lie **exactly on the same designated flat
plateau**, not merely close to a sine maximum. Their radii satisfy

    rho_+,rho_->=(R/3)rho>e rho,

so their magnitudes are at least e^p rho^p>=(1+p)rho^p.
The true departure value lies in [−rho^p,rho^p]. Consequently

    delta_w^2 F_r>=2p rho^p on A_+,
    delta_w^2 F_r<=−2p rho^p on A_-.                       (FPL10)

Every actual receiver, regularization term, position term, and
true departure is retained in this inequality.

Define the signed full responses of these selected annuli by

    J_+=(1/2) integral_(A_+) delta_w^2 F_r nu(dw),
    J_-=(1/2) integral_(A_-) delta_w^2 F_r nu(dw).

Since

    nu(A_+)=(S_d/sigma)(L_+rho)^(-sigma)
                                   [e^(sigma delta)-e^(-sigma delta)]
              >=2S_d delta e^(-2sigma)R^(-sigma)rho^(-sigma),

and identically for A_-, we obtain

    J_+>=c_(d,sigma) p rho^(p-sigma),
    J_-<=−c_(d,sigma) p rho^(p-sigma).                     (FPL11)

This linear p factor is the improvement over the sine template.
The annulus width and receiver alignment no longer shrink with p.

## FPL4. An exact row with a finite-rate correction

Put

    G_r=v.grad_X F_r-L_1 F_r.

By FPL7, |G_r|<=C rho^(p-sigma). On Omega choose the actual response
with matching sign:

    if G_r>=0:   c_r=G_r/J_+,    A_r=A_+;
    if G_r<0:    c_r=G_r/J_-,    A_r=A_-.

Both branches have

    0<=c_r<=C_0/p.

Define

    a_r(X,v,w)=1+c_r(X,v)1_(A_r(X,v))(w) on Omega,
    a_r=1 outside Omega, including its boundary.            (FPL12)

The responses J_+,J_- contain the FULL profile; no departure or
receiver term has been replaced by its leading approximation. They
are Borel functions of (X,v), and their signs and lower bounds hold
at every core point. Thus a_r is Borel, even in w, and lies in
[1,1+C_0/p]. It has exactly the generator action

    L_(a_r)F_r=L_1 F_r+c_r J_(chosen)
                           =v.grad_X F_r on Omega.         (FPL13)

Set H_r=0 on Omega and H_r=v.grad_X F_r-L_1 F_r outside, with the
outside branch at the boundary. Then the exact stationary equation
holds everywhere. The correction is supported away from zero at
each phase point, and rho_r>=r, so for each fixed r its total extra
proposal rate has a finite global bound C p^(-1)r^(-sigma).
This observation is not needed for the PDE construction, but shows
that it uses a literal finite-rate modification of the additive stable
row, rather than an undeclared limiting state-dependent law.

Outside Omega the radius is bounded below by epsilon, fixed independently
of p and r. The profile, its local derivatives, and its complete stable
tail are therefore uniformly bounded in both parameters. Since the
cutoffs have compact support, the transport term is also globally
bounded, including for exterior velocities. Hence

    sup_(p<=p_0, r<epsilon/4) [||F_r||_infty+||H_r||_infty]
                                                    <=C_(d,sigma). (FPL14)

The original interior equation, the full exterior values, bounded
classical data, and the exact actual forcing are all explicitly
verified. No reference-Kato or source-receiver symmetry premise has
been added.

## FPL5. Arbitrary lower coefficient and explicit spatial failure pairs

For a prescribed lambda>0, use the exact spatial change X=lambda x:

    f_r(t,x,v)=F_r(lambda x,v),
    k_r(t,x,v,w)=lambda a_r(lambda x,v,w),
    h_r(t,x,v)=lambda H_r(lambda x,v).                      (FPL15)

Then

    v.grad_x f_r=lambda v.grad_X F_r,
    L_(k_r)f_r=lambda L_(a_r)F_r,

so the original equation holds exactly. Condition FPL1 ensures
lambda<=k_r<=Lambda. The row is even, Borel, and the complete profile
is bounded on D; its forcing is bounded by C lambda. The fixed
spatial scaling does not require the transformed cutoff support to
lie inside B_1: F_r and H_r are globally defined, and only the equation
on the original Q is being asserted.

Take r_n=e^(-2n) and, at t=3/4 and v=0, compare

    x_n=0,
    x'_n=lambda^(-1) sqrt(e^(2q)-1) r_n^q e_1.              (FPL16)

The two radii in the X variable are r_n and e r_n. The plateau values
are respectively +1 and −1, so for large n (when the cutoffs are one),

    |f_(r_n)(3/4,x_n,0)-f_(r_n)(3/4,x'_n,0)|
                         =(1+e^p)r_n^p>=2r_n^p.           (FPL17)

Both points are in the target interior for all sufficiently large n.
Their Euclidean distance is the fixed factor
lambda^(-1)sqrt(e^(2q)-1) times r_n^q. Therefore the C^alpha
quotient diverges for every alpha>p/q, while the data bound in FPL1
remains uniform. This proves the sufficient construction and its
exponent obstruction.

A single fixed amplitude normalization can make the data norm at most
one; because FPL14 is uniform in p, that normalization can be chosen
independently of p for each fixed lambda. It does not change k_r.
It still does not permit p to decrease to zero at one fixed contrast:
FPL1 requires increasing Lambda/lambda, and the necessity below shows
that this is intrinsic to this fixed shape.

## FPL6. Exact necessary contrast asymptotic for any row, all dimensions

At x=v=0 and r_n=e^(-2n), the true normalized velocity increment is

    [F_(r_n)(0,r_n y)-F_(r_n)(0,0)]/r_n^p
          =(1+|y|^2)^(p/2)
                    chi[-(1/2)log(1+|y|^2)]-1,            (FPL18)

until the remote cutoff is encountered. Put

    tau=(1/2)log(1+|y|^2),
    W_sigma(tau)=e^(2tau)(e^(2tau)-1)^(-(sigma+2)/2),
    g_p(tau)=e^(p tau)chi(-tau)-1.

Define per unit sphere area

    P_(sigma,chi)(p)=integral_0^infinity (g_p)_+ W_sigma,
    N_(sigma,chi)(p)=integral_0^infinity (g_p)_- W_sigma,

and the exact constants

    A_(sigma,chi)=integral_(chi(-tau)=1) tau W_sigma(tau)d tau,
    D_(sigma,chi)=integral_0^infinity [1-chi(-tau)]W_sigma(tau)d tau.
                                                                  (FPL19)

Then

    P_(sigma,chi)(p)/p -> A_(sigma,chi)>0,
    N_(sigma,chi)(p)   -> D_(sigma,chi)>0.                  (FPL20)

For the first limit, pointwise

    (g_p(tau))_+/p -> tau 1_(chi(-tau)=1).

The domination

    (g_p)_+/p<=(e^(p tau)-1)/p<=tau e^(p_0 tau)

is integrable against W_sigma when p_0<sigma: near zero its product
is O(tau^(-sigma/2)), and at infinity it decays exponentially. The
positive plateau near zero has nonzero length, so A>0. For the
negative limit use dominated convergence; its integrand vanishes on
the positive plateau near zero and is bounded by 1+e^(p_0 tau) on
the remainder. The negative plateau near tau=1 gives D>0. Both
constants are finite. The sphere area S_d cancels from their ratio.

For each fixed p<sigma, the complete cutoff curvature masses at
(0,0), divided by r_n^(p-sigma), converge to S_d P_(sigma,chi)(p)
and S_d N_(sigma,chi)(p). The cutoff error is only a remote tail of
C(1+|y|^p)|y|^(-d-sigma), which is integrable. Thus full actual
receiver/departure values pass to the stated limit.

At those points time and transport derivatives vanish. If

    Lambda P_(sigma,chi)(p)<lambda N_(sigma,chi)(p),

the maximal allowed generator is at most a strictly negative multiple
of r_n^(p-sigma), irrespective of the row's choice. The extremal
operator of each fixed smooth bounded profile is continuous. Therefore
this strict sign persists on an open neighborhood, forcing the original
essential ||h_r||_infty to diverge as n increases. A bounded-forcing
family must consequently satisfy

    Lambda/lambda>=N_(sigma,chi)(p)/P_(sigma,chi)(p)
                  =[D_(sigma,chi)/A_(sigma,chi)+o(1)]/p.    (FPL21)

This necessity allows every admissible row, not only FPL12. It proves
FPL2 and the sharp contrast order within this explicit fixed-shape
family. It uses first the fixed-p small-r limit and only then the
p-to-zero asymptotic, preserving the target quantifiers exactly.

## FPL7. What this advances and what remains

The flat plateaus keep a full-width receiver set at its extreme value.
At a departure extreme, the next larger-radius plateau gains amplitude
of order p. That gain can offset the stable floor when the upper row
is of order 1/p. The negative-plateau test shows why fixed contrast
cannot pay this as p goes to zero.

This is stronger than the sine-family polynomial/logarithmic contrast
bounds because the limiting velocity shape has a positive-measure
set of maximizing receivers. It is an actual family under the original
classical/full-tail/source assumptions, not a numerical construction
or a statement about a modified kernel class.

A fixed-contrast disproof would need a changing profile mechanism for
which the necessary gain/loss ratio does not collapse with p, while
retaining all target hypotheses and a uniform data norm. FPL does not
provide that mechanism. A positive theorem would need a structural
lower exponent compatible with FPL3; no such general proof is given.

## Dependencies and review scope

The smooth kinetic radius is inherited from KRL and HCP. Its estimates,
all needed generator bounds, exact finite-annulus row, source and
exterior verification, spatial-pair failure, normalization, and
necessary contrast asymptotic have been reconstructed in this note.
No external theorem or numerical experiment is load-bearing.
Independent review is requested before assigning checked status.
