# The native finite-tail debit reduces to one nonnegative regression square

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **NTR34**.
Status: exact same-carrier finite-tail algebra and vanishing native
corrections. The remaining uncoloured adjoint action has no proved
favourable sign. In particular no bound on the optimal ODP dual
multiplier is asserted.

## 1. Sources, prior related cancellation, and the actual resources

Complete sources read: ODP32 **9edd85a43b8cd33bbb186cfeefc1c6de509875ac**
and its audit **4d77393a6e47ee354cca60ccb995266238744f68**; ZDH32
**5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78** and its matching audit;
TQB34 **c3d2ed820c3360dcb24e187763db23c14d3377d8**; TNF34
**250428fa0a10d842a2b064b57104de5465d05612**; and HLC34
**645992ae10a2919df54b5c4b88b09a5caf52d58b**.

Prior QSD, `../../2026-11-15-continuation/notes/spatial_native_quadratic_sector_cancellation_and_uncolored_adjoint_gate.md`,
**b2a3a73f191efa766fc21411a36ad74e2e478f8c**, was also read in full.
It already uses true harmonic/Bellman square work to reduce a different
sheared source-descendant current to an uncoloured nonnegative square.
The present calculation is the direct posterior-regression analogue
for TQB's SAME finite positive physical tail and conservative carrier.
There is no shear, changed ground, or replacement source law.

At a finite classical stage use TNF's actual conservative law with
immutable initial label I, source stop tau_j, and original field W_j.
Set

    u_j=clip_[0,1] W_j.

ODP12--13 remain available on this actual drift-preserving law,
regardless of which bounded posterior functional originally selected
its common row. In particular, for fixed native alpha,

    sup_(t<=T) E[1_(t<tau_j)|I-u_j(t,Z_t)|]
                                  <=C_T alpha+o_j(1),
    E int_0^(T wedge tau_j) Gamma_(q_j) W_j(t,Z_t)dt
                                  <=C_T alpha+o_j(1). (R1)

Every true receiver, including a jump crossing the stop box, is in
Gamma. These are the original clipped-fidelity and full squared-jump
resources, not an absolute paired-curvature estimate. After exit the
clipped error is merely bounded by one; its extra mass is the true
exit probability tending to zero j-first.

## 2. One actual posterior and its nonnegative backprojected square

Fix physical t and positive observation age h. The passive full
conservative populations, including their actual past, are

    a_i=K_h*Law(Z_t;I=i),       a=a0+a1,       pi=a1/a.

Use this SAME actual posterior throughout. Backproject only the
bounded output functions:

    A_h(z)=int K_h(y-z)pi(y)dy,
    B_h(z)=int K_h(y-z)pi(y)^2dy,
    R_h(z)=B_h(z)-2u_j(z)A_h(z)+u_j(z)^2
          =int K_h(y-z)[pi(y)-u_j(z)]^2dy.         (R2)

Thus 0<=A_h,B_h,R_h<=1. The square contains the actual original
field at its original sender, not a height at a copied endpoint.
No physical derivative of the clipped field is taken below.

Let M_h=int a pi(1-pi). The literal joint experiment (Z,I,Y=Z+N)
has E[(pi(Y)-I)^2]=M_h. Since both I and u_j lie in [0,1],

    |int R_h dmu_t-M_h|
       <=2 E|I-u_j(t,Z_t)|.                       (R3)

This identifies the mass of the regression square up to the actual
native fidelity error, without changing the optimal classifier.

## 3. Exact finite-tail algebra on the original source carrier

Let L_(R,tail) be the positive residual tail generator of TQB, with
R=kappa h^(1/sigma). Write its actual source kernel as kappa_R(z,dw)
(this notation is a kernel, not the scalar split parameter), and put

    r_R(z)=int kappa_R(z,dw)<=C R^-sigma,
    Gamma_R(f,g)(z)=int Delta_w f(z)Delta_w g(z)kappa_R(z,dw).

The kernel is finite, even, retains every velocity receiver, and is
dominated by the full original physical q_j kernel. Its generator is
the ordinary receiving-minus-sending finite integral. The exact
quadratic tested current of the PASSIVE cohorts is

    Tail(t,h)=E[L_(R,tail)B_h(Z_t)
                           -2 I L_(R,tail)A_h(Z_t)]. (R4)

Indeed the two backprojected classifiers are B_h and 1-2A_h+B_h.
Replacing I only in this literal expectation by u_j costs at most

    2 sup_z r_R(z) E|I-u_j|.                       (R5)

No test is re-optimized, so no posterior or receiving-density
comparison is hidden in this bound.

The complete product identity gives

    L_(R,tail)B_h-2u_j L_(R,tail)A_h
       =L_(R,tail)R_h
           -2(u_j-A_h)L_(R,tail)u_j
           -Gamma_R(u_j)+2Gamma_R(u_j,A_h).        (R6)

This holds for any bounded measurable u_j because the tail is a
finite kernel; smooth approximations of the clipping are unnecessary.
Its signs follow from L(fg)=f Lg+g Lf+Gamma(f,g).

Since |u_j-A_h|<=1 and 0<=A_h<=1,

    |L_(R,tail)u_j|<=sqrt[r_R Gamma_R(u_j)],
    |Gamma_R(u_j,A_h)|<=sqrt[r_R Gamma_R(u_j)],
    Gamma_R(u_j)<=Gamma_(q_j)W_j.                 (R7)

The last inequality uses the Lipschitz clipping and the actual kernel
domination. Thus, restricted to live sources, every term in R6 except
the NONNEGATIVE-SQUARE adjoint action L_tail R_h is paid by the
once-counted original squared-jump resource, with its real tail rate.

If desired, the bounded parallel term in R6 may use the RAW W_j:
the function W_j-clip W_j is also one-Lipschitz as a scalar function
of W_j, so replacing L_tail u_j by L_tail W_j has the same bound R7.
This pays a bounded multiple of the original W tail curvature.
It does not bound an arbitrary or optimal dual multiplier multiplying
that curvature.

## 4. The full weighted native error is explicit and vanishes

Let w_age(h)=(H/h)^delta, 0<=delta<1/2, e<h<H and T<=1/4.
Write

    E_j=int_0^T E[1_(t<tau_j)Gamma_(q_j)W_j]dt,
    f_j=sup_(t<=T)E[1_(t<tau_j)|I-u_j|],
    x_j=P(tau_j<=T),
    J_crit=int_e^H w_age(h)dh/h.

For delta>0, J_crit=[(H/e)^delta-1]/delta; at zero it is log(H/e).
Integrating R5--7, using Cauchy in the ORIGINAL physical time/source
measure before any native limit, gives

    |int_0^T int_e^H w_age(h)
             [Tail(t,h)-int L_(R,tail)R_h dmu_t]dhdt|
       <= C H E_j/(1-delta)
          + C kappa^(-sigma/2) sqrt(T H E_j)/(1/2-delta)
          + C kappa^-sigma T J_crit (f_j+x_j).     (R8)

For sources already beyond tau_j both Tail and the bounded-square
generator action are at most a constant times their finite rate;
this is the x_j term. No post-exit squared-jump source is assumed.
The same inequality holds on the shrinking wedge by restriction of
the nonnegative bounds.

At fixed alpha,e,delta,kappa, take j FIRST. R1 gives E_j=O(alpha),
f_j=O(alpha), while x_j->0. On the QFF/FFD diagonal with kappa a
fixed power of delta, or on any slower fine diagonal for which
alpha kappa^-sigma J_crit->0, the entire right side tends to zero.
Consequently the actual native tail debit is, up to a vanishing error,

    -int w_age(h) int L_(R,tail)R_h(z)mu_t(dz) dhdt. (R9)

No Gaussian/Stein bridge is used and no original jump is charged
once per age without displaying its exact integrated price.

## 5. The original-curvature obstruction is narrowed, not removed

The exact regression identity has paid the bounded W-parallel part
and all native square-work/fidelity errors. The remaining test R_h
is a bounded, nonnegative, tag-independent square on the ORIGINAL
uncoloured physical carrier. Its mass is the actual colour overlap
up to R3. This is a structural source-compatibility refinement of
HLC's purely frozen rate-biased covariance identity.

However positivity of R_h and of the physical tail does not imply
int L_tail R_h dmu>=0 for an arbitrary nonstationary physical measure.
The bare lower bound is still -C R^-sigma int R_h dmu. Applying
the physical equation to R_h would require its full physical-time,
transport and auxiliary derivatives, including the actual posterior
dependence. Those terms are not discarded here.

Similarly, ODP's exact constrained dual minimizes over ALL scalar
multipliers of delta_w^2 W_j. R6 supplies one bounded, explicitly
paid parallel component; it does not prove that the minimizing
multiplier is bounded or that the remaining nonnegative-square
curvature is transverse to the original W curvature. A strict
lower bound for R9, or a lawful optimization argument addressing
that final issue, is still required to contradict the native
tail criteria in TNF or SWQ.
