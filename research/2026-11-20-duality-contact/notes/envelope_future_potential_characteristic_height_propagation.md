# FCP35 — A future potential gives deterministic transport of finite height

20 November 2026. Author: /root/envelope.
**Auxiliary theorem for rows independent of phase; exact singular-height
classification.** The full repository target remains open.

This note continues FHD35, exact blob
\`d5af10f3c1715b6b14d68b20eb995bfa2486a282\`, and HCL35, blob
\`7bbebc0f737be1d28f67366f9d00a3f5d381de22\`. It does not replace a
rough phase-dependent row by a frozen one. Its positive conclusion explains
one actual regularization estimate that would make the HSP35 all-time
height trace substantially stronger than an ordinary crossing receipt.

The older RCL32 (\`aedc363fa189b64c09dce2145bec46da37557fa7\`) and MFC
(\`676e0d3f6f971f02a76327051459da65298e5784\`) were recovered and read
completely. They already give the lawful randomized same-time crossing
receipt, its inverse-width cost, and the obstruction to discarding the
line-time disintegration. No new coarea conclusion is asserted here.
ASC28 (\`597b7a7e4caa00927dc96026bb6837629023bf57\`) and SDP34
(\`43a0b940e5202ef055057cb3d4a0ec0ec0901d2a\`) were also read in full
before choosing this different positive-potential calculation.

## C1. Exact rows, source, and future strip

Let 0<sigma<2, 0<lambda<=Lambda, and let k_n(t,w) be deterministic,
jointly measurable, increment-even rows satisfying

    lambda<=k_n(t,w)<=Lambda.                            (C1)

They may depend arbitrarily on time, the increment, and n, but NOT on
the source phase (x,v). Put

    L_n(t)f(z)=1/2 integral delta_w^2 f(z) k_n(t,w) nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,
    P_n=partial_t+v.grad_x+L_n(t),
    E_h(x,v)=(x+h v,v).                                  (C2)

Fix S>0 and 0<b<S. Let F_n>=0 be classical on the full phase space and
the time strip [0,S], with

    |P_n F_n|<=A,       F_n(0,z_0)<=H_0.                 (C3)

At each fixed n assume global boundedness, or a uniform-in-time growth
bound C_n(1+|z|)^q with a fixed q<sigma, sufficient for its true full
Dynkin and variation-of-constants identities. C_n need not be uniform.
The source bound and nonnegativity are global on this strip; a merely
local PDE with unpriced exterior receivers does not satisfy C3.

Everything below is uniform in n on the smaller future-buffered strip
[0,S-b]. It allows an arbitrarily large terminal height amplitude.
No uniform integrability of terminal first height moments is assumed.

## C2. The elementary time-dependent kernel extension

The only external estimate used is the relative phase derivative bound
for the ISOTROPIC constant-row kinetic kernel p_h^{lambda/2}. It follows
by dividing Theorem 1.1(ii) by Theorem 1.1(i) in Hou--Zhang,
*Heat kernel estimates for nonlocal kinetic operators*,
arXiv:2410.18614v2:

https://arxiv.org/html/2410.18614v2#S1.SS1

The assumptions (1.4), the transition formula (1.9), and the estimates
(1.13)--(1.14) were opened directly. At each fixed derivative order,

    |D_x^j D_v^l p_h^{lambda/2}|
       <=C_(j,l) h^[-j(1+1/sigma)-l/sigma]
                                      p_h^{lambda/2}.  (C4)

Here j,l denote any fixed component/multi-index derivative of that order;
finite dimensional constants are included in C_(j,l). These are
derivatives in the final phase.

The time-inhomogeneous transition law for C1 is constructed from the
additive velocity process with deterministic compensator
k_n(t,w)nu(dw)dt. Split it into the independent sum of the isotropic
constant branch lambda/2 and the nonnegative residual branch
k_n-lambda/2. Their kinetic phase noises add. Therefore, at time
s<t, with h=t-s, the transition density has the form

    K_(n;s,t)=p_h^{lambda/2}*eta_(n;s,t),                (C5)

where eta_(n;s,t) is the probability law of the residual kinetic phase
increment. Its full receiving measure is retained. Thus C4 holds for
K_(n;s,t) with exactly the same constants by differentiating the first
factor and integrating against the positive measure eta.

The transition from an initial phase z has density
K_(n;s,t)(y-E_h z). In particular derivatives in the INITIAL velocity
are h D_x+D_v on the kernel, so C4 implies

    |D_(v,initial)^l K_(n;s,t)(y-E_h z)|
                           <=C_l h^(-l/sigma)
                                           K_(n;s,t)(y-E_h z). (C6)

Initial spatial derivatives have scale h^(-1-1/sigma).
These conclusions do not require any regularity of k_n in t or w.

C5 is an independent-increments argument. It is not a conditioning
argument for arbitrary adapted rows: if the coefficient process depends
on the driving noise or on the phase, conditioning on that process does
not make the split branches independent. C5 is not asserted in that
case.

## C3. One fixed future terminal potential

Let g_n=P_n F_n and define, using the SAME terminal time S throughout,

    U_n(t,z)=P_(n;t,S) F_n(S,.) (z)>=0,
    J_n(t,z)=integral_t^S P_(n;t,r)g_n(r,.) (z)dr.     (C7)

The exact full-tail identities are

    F_n=U_n-J_n,       |J_n(t,z)|<=A(S-t),
    P_n U_n=0.                                         (C8)

The final identity holds a.e. in t, classically in phase. At each fixed
stage, the boundedness/growth assumption in C1 justifies it by the
additive-process evolution and localization. Differentiating in phase
is justified by C4--C6 and the same integrability.

For t<=S-b, C4--C6 give, globally in phase,

    |grad_z U_n|<=C_b U_n,
    |D_v^2 U_n|<=C_b U_n.                              (C9)

The constants may depend on b,S,d,sigma,lambda, and Lambda, but not n
or the terminal height. The initial-velocity derivative is the actual
derivative of the future potential as a function of its source phase.

If U_n vanishes somewhere, the strict positivity of K makes its
nonnegative terminal datum zero almost everywhere. The following
inequalities then follow directly with zero left side. Otherwise
integrating the logarithmic-gradient bound gives

    U_n(t,z')<=exp(C_b |z'-z|) U_n(t,z).                (C10)

## C4. An upper material derivative, with the complete original row

For |w|<1, use the actual second derivative bound in C9 along the
velocity segment and C10 to obtain

    delta_w^2 U_n(t,z)>=-C_b |w|^2 U_n(t,z).

For |w|>=1, nonnegativity gives
delta_w^2 U_n(t,z)>=-2U_n(t,z). Integrating these two inequalities
against the ORIGINAL k_n(t,w)nu(dw), including its entire tail, yields

    L_n(t)U_n(t,z)>=-C_b U_n(t,z).                     (C11)

Only the negative part is estimated; large positive receiving heights
are retained. The constant in C11 is finite because sigma<2 for small
marks and sigma>0 for large marks. In conjunction with C8 this gives

    (partial_t+v.grad_x)U_n<=C_b U_n.                  (C12)

Consequently, for 0<=s<t<=S-b, the actual deterministic free
characteristic satisfies

    U_n(t,E_(t-s)z)<=exp[C_b(t-s)] U_n(s,z).           (C13)

At fixed n the characteristic function is locally absolutely continuous,
and integration of C12 proves C13 even when the row is only measurable
in time. No stochastic crossing or occupation trace is used.

Combining C8, C10 and C13 gives the explicit point-to-point estimate

    F_n(t,z') <=
       exp{C_b[(t-s)+|z'-E_(t-s)z|]}
                       [F_n(s,z)+A(S-s)] + A(S-t).    (C14)

This is a global, future-buffered positive-height estimate for the
declared class. Its dependence on the displacement is exponential.
It does not assert a local kinetic Harnack inequality for unrestricted
exterior data.

In particular, C3 implies a uniform bound for F_n on every compact
phase set throughout [0,S-b]. The same conclusion follows from a tight
entrance distribution with bounded expected entrance height: restrict
to a compact entrance set of probability at least p>0 and integrate
C14 there, paying the actual factor p^(-1). A pointwise entrance bound
is sufficient here and no such factor is hidden.

## C5. What C14 would do to finite-height colours

Suppose along a fixed sequence one has joint lower traces h_i of
two nonnegative families F_(i,n), each satisfying C1--C3 with its own
phase-independent row but common structural constants. If
F_(i,n)(s,z_(i,n)) remains bounded and z_(i,n)->z_i in a compact set,
then C14 gives a uniform bound for F_(i,n)(t,z') on every compact
future set t<=S-b. Thus both h_0 and h_1 are finite there.

A native complementary lower trace cannot have both heights finite at
the same phase point. Hence this class would give a direct contradiction
from two finite entrance heights; it does not need to sample a receiver
at a singular spatial crossing. This is a conditional application of the
stated positive theorem, not an assertion that native rough rows meet it.

The distinct useful estimate is C11/C12: a positive future potential
has a uniformly controlled NEGATIVE full generator and therefore an
upper material derivative. In the actual rough-row problem, a comparable
estimate would have to be proved on the same original source carrier.
A theorem about time-erased projection, normal-image mass, or merely
finite integrated height activity does not provide C11.

## C6. Uniform phase moduli and the singular-height consequence

C6 and positivity imply for any bounded test f

    |P_(n;t,t+r) f(z+(0,w))-P_(n;t,t+r) f(z)|
        <=C ||f||_infinity min(1,|w|r^(-1/sigma)).     (C15)

Using C7--C10 and the compact bound from C14 gives exactly the local
velocity moduli of FHD35, now uniformly over the time-dependent rows C1:

    |Delta_w F_n|<=C_K omega_sigma(|w|),              (C16)

where omega_sigma(r) is r^sigma if sigma<1,
r[1+|log r|] if sigma=1, and r if sigma>1, for 0<r<1/2.
Likewise the initial-spatial derivative estimate and splitting the
bounded source integral at r=|h_x|^(sigma/(1+sigma)) give

    |F_n(t,x+h_x,v)-F_n(t,x,v)|
                       <=C_K |h_x|^(sigma/(1+sigma)). (C17)

No temporal equicontinuity is claimed. FHD35 exhibits an interior
downward time layer even for a constant row and zero source.

For r_n=F_n/(1+F_n), C16 implies

    sup_(t,z in K) integral_(|w|<epsilon)
                |Delta_w r_n|^2 k_n(t,w)nu(dw)
                                        <=C_K v_sigma(epsilon), (C18)

where v_sigma(epsilon)->0 and can be taken to be epsilon^sigma,
epsilon[1+|log epsilon|]^2, or epsilon^(2-sigma) in the three
respective cases. The bound is UNIFORM IN n before taking epsilon to zero.

Now use the actual normalized-height control notation of HSP35 v2,
exact blob \`fe42198eb3ab21c7ab8715666a791b6ec58385e8\`:

    S_(n,1)=A-P_n r_n>=0,
    q_n=(1+S_(n,1))^(-1),
    beta_n=q_n P_n r_n=(A+1)q_n-1,                  (C19)

and retain the full joint jump mark
(w,zeta) with zeta=r_n(t,z+(0,w))-r_n(t,z). Suppose the corresponding
state-activity controls are tight on compact source phase sets, as
required separately in HSP/HAT. No activity tightness is inferred
solely from an ordinary mean-height bound.

For every limit of these controls:

1. C18 rules out a vertical diffusion defect and any additional
   height martingale quadratic variation at physical marks w=0.
   This is precisely the uniform small-mark-square criterion,
   also after multiplication by 0<=q_n<=1.

2. For epsilon<=|w|<=R, a limiting control with q=0 has no jump mass,
   since its physical marginal is q k nu and k is uniformly bounded.
   The far physical-mark mass is uniformly at most C R^(-sigma).
   Exhausting annuli therefore leaves no nonzero physical jump and
   no extra vertical jump at q=0.

3. The normalized drift identity C19 is closed. Hence the singular
   q=0 operator is exactly

       B f(z,r)=-partial_r f(z,r).                    (C20)

There is no vertical diffusion or vertical Levy kernel in C20.
For q>0, no additional vertical diffusion concentrated at w=0 is
created either; genuine joint physical/height jumps remain.

The assertions concern the normalized CONTROL closure and its forward
equation. A separate representation is needed to describe a pathwise
singular clock. They do not identify a singular random activity measure
with the ordinary physical occupation measure. In any such representation,
C20 is favorable downward height transport; a collapsed interval can
still produce a downward physical-time height jump.

FHD35's explicit family has exactly the remaining type of defect:
the height-square martingale contribution of its remote receiving
channel vanishes, while the first receiving-height work stays nonzero.
Thus C20 cannot be replaced by zero under C1--C3.

## C7. Remaining target obligation

C14 is the desired type of deterministic propagation once the positive
future potential is regularized on its true carrier. The proof uses
the phase independence of C1 twice: the independent baseline convolution
C5 and the exact future evolution C8. Neither step is available merely
from a measurable ellipticity interval for k(t,x,v,w).

For the target, a genuine route would have to establish a source-paid
substitute for C11/C12 (or a comparison of actual future potentials
strong enough to imply it) while retaining all receivers and the
rough source dependence. HSP's optional own-height trace, RCL's
randomized receipt, and finite total singular activity alone are
insufficient premises. This note does not claim a full target proof.
