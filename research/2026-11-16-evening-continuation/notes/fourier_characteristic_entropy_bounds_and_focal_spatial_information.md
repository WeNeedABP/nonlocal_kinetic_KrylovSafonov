# Physical-time entropy characteristics and direct focal spatial information

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Identifier: FCS26, version 2 (characteristic-coordinate wording only).
Status: independently audited NO_GAP_FOUND auxiliary theorem; the v1
audit requested only the explicit coordinate wording corrected below.
No density, unblurred overlap, or target Holder theorem is asserted.

The full posterior entropy-deficit mechanism is inherited FHB, not a
new result of this continuation. This note makes two separate further
deductions: a pointwise positive-physical-time version of its integrated
bound, and a direct spatial bound through the actual ballistic forecast.
The latter has the explicit coefficient 1-lambda/Lambda at EVERY fixed
structural contrast. It does not project the phase estimate by discarding
an unknown conditional velocity entropy.

## 1. Exact actual-law scope

Fix d>=1, 0<sigma<2, and 0<lambda<=Lambda. Normalize the full isotropic
stable Levy measure nu_sigma by its symbol -|xi|^sigma. Let (X,V) be an
EXISTING conservative kinetic semimartingale on [0,T_*], with

    X_t=X_0+int_0^t V_s ds,

no continuous velocity martingale, zero symmetric-truncation drift, and
predictable jump compensator

    q_t(omega,w) nu_sigma(dw)dt,
    lambda<=q_t<=Lambda,       q_t(omega,-w)=q_t(omega,w).   (FCS1)

The coefficient may depend on the entire past. A common Borel phase
field is a special case. Assume a finite initial moment of one fixed
0<beta<min(1,sigma). Then the usual actual-row maximal estimate gives
a bounded beta moment of the path supremum on the fixed horizon.
Constants below may depend on that moment, beta, and T_*.

All assertions concern these same original laws. No raw Borel
martingale-problem construction or Markov selection is implicit.

Let p_h be the ordinary d-dimensional isotropic stable density with
Fourier transform exp(-h|xi|^sigma). Write

    q_d=d/sigma,       theta_e=1-lambda/Lambda.

For every fixed 0<a<=b<=T_*, uniformly in T in [a,b] and 0<h<=1,

    Ent(p_h*Law(X_T)) <=theta_e q_d log(1/h)+C,             (FCS2)
    int (p_h*Law(X_T)) log_+(p_h*Law(X_T))
                      <=theta_e q_d log(1/h)+C.           (FCS3)

Consequently, for componentwise integer spatial cells and 0<r<=1,

    H(floor(X_T/r)) >= (lambda/Lambda)d log(1/r)-C.         (FCS4)

Here H is discrete Shannon entropy. The initial moment makes it finite
for every fixed r. Thus the lower spatial information dimension,
defined by the liminf of this cell entropy divided by log(1/r), is at
least d lambda/Lambda at every T>0.

This is a pointwise physical-time quantized-information conclusion.
It is not a Hausdorff dimension assertion and does not imply absolute
continuity, uniform integrability, or overlap between two populations.
A Shannon bound alone can even coexist with an atomic part; the
separate inherited CPC anti-concentration theorem has stronger
antiatomic content.

## 2. A characteristic consequence of the inherited phase estimate

Use the two-oblique kernel K_h of FHB, with

    Q=d(1+2/sigma), E(t,h)=Ent(K_h*Law(X_t,V_t)).

FHB10--15, equivalently the independently reconstructed UPI19, give
for fixed structural constants c0>0 and K>=0,

    partial_t E +(c0+K)D_h <= K Q/h,
    partial_h E=-D_h.                                    (FCS5)

Set c=c0+K and theta=K/c<1. The same inequality says

    (partial_t-c partial_h)E <=K Q/h.                     (FCS6)

For 0<=s<t<=T_* and h>0 with h+c(t-s)<=1, its characteristic formula is

    E(t,h)
      <=E(s,h+c(t-s))
           +theta Q log((h+c(t-s))/h).                   (FCS7)

Indeed set h(u)=h+c(t-u). Its derivative is -c, and integrate FCS6
from u=s to u=t. The forcing integral is

    int_s^t KQ/[h+c(t-u)]du
               =(K/c)Q log((h+c(t-s))/h).

This retains the physical incoming face at the larger auxiliary
height. There is no terminal entropy face to estimate in this
one-sided characteristic comparison.

For any positive physical-time buffer a, take

    delta=min(a/2,1/(4c)),    s=t-delta,

and 0<h<=1/2. The enlarged auxiliary age lies in a fixed compact
subinterval of (0,1]. Its density is uniformly bounded by the kernel
bound, so the first entropy on the right of FCS7 is bounded above
uniformly. Hence

    Ent(K_h*Law(X_t,V_t)) <=theta Q log(1/h)+C_a,
                   a<=t<=T_*, 0<h<=1.                   (FCS8)

The case 1/2<h<=1 is paid directly by the kernel bound. The negative
entropy has the usual uniform moment bound, so FCS8 also holds with
positive entropy. UQC's quantization argument therefore yields its
phase cell-entropy lower bound at each buffered physical time, not
only after averaging over physical time.

This does not iterate theta toward zero. Restarting FCS7 at a later
physical time still accumulates the same Q/h forcing on every
auxiliary scale. In particular the phase estimate alone still
gives only the spatial coefficient d(1+1/sigma)-theta Q after the
velocity cell entropy is subtracted. Section 4 below obtains FCS2
by a different exact projection.

### Weak characteristic justification

For h in a fixed positive compact interval, the actual marginal laws
are narrowly continuous in t: the bounded stable row has no deterministic
jump times and the kinetic coordinate is continuous. Convolution then
gives pointwise and L1 continuity of the bounded densities. On bounded
sets, r log r is uniformly continuous for r in a fixed bounded interval.
Outside a large ball, positive entropy is bounded by a constant times
the mass, and negative entropy is paid by a reference
c exp(-<z>^gamma), 0<gamma<beta. The spare beta moment gives uniform
gamma-moment tails. Hence E(t,h) is jointly continuous for h>0.

The fixed-positive-height weak entropy construction in FHB/UPI gives
FCS6 distributionally on every such rectangle. Equivalently, retain
the positive-reference regularization, obtain its integrated inequality,
and then pass to the limit with the same moment payment. Use the invariant coordinate k=h+ct and explicitly define
F(t,k)=E(t,k-ct). Then partial_t F=(partial_t-c partial_h)E,
so the change of coordinates turns the left side into one
distributional time derivative. A continuous distributional
subsolution of that scalar inequality obeys the integrated inequality
on every characteristic: this follows by convolution on a compact
interior rectangle, ordinary integration of the smooth inequality,
and uniform convergence of the continuous function. Physical endpoints
follow from the just-established continuity. This proves FCS7 without
assuming a separate first velocity moment or differentiability of the
original coefficient.

## 3. A sharp physical pair inequality, with its exact joint cost

This elementary inequality is the direct UPI23 refinement. It is
reproved here because its coefficient is essential to FCS2.

At one spatial observation pair let j(omega),j'(omega)>0 be integrable
latent densities with

    rho=E j, rho'=E j', A=E(qj)/rho, A'=E(qj')/rho',
    lambda<=q(omega)<=Lambda.

The SAME latent coefficient q appears at both observation points.
Then

    (rho'A'-rho A)log(rho'/rho)
       >= lambda(rho'-rho)log(rho'/rho)
          -(Lambda-lambda) B,                            (FCS9)

where the exact joint-minus-marginal entropy dissipation is

    B=E[(j'-j)log(j'/j)]-(rho'-rho)log(rho'/rho)
     =rho' KL(pi'||pi)+rho KL(pi||pi') >=0,               (FCS10)

and pi=j dP/rho, pi'=j' dP/rho'.

To prove FCS9, orient rho'>=rho, put r=rho'/rho, and let
m=E(j-j')_+. Boundedness of q gives

    E[q(j'-j)] >=lambda(rho'-rho)-(Lambda-lambda)m.        (FCS11)

It remains to show B>=m log r. Under pi set t=j'/j, so E_pi t=r.
For phi(t)=(t-1)log t, phi''(t)=1/t+1/t^2>0. Its tangent remainder
at r satisfies

    phi(t)-phi(r)-phi'(r)(t-r) >=log r (1-t)_+.            (FCS12)

For t>=1 this is ordinary convexity. For 0<t<1, subtract the right
side. The derivative of the remainder is

    log t-1/t+1/r <0,

and its value at t=1 is (r-1)^2/r>=0. Thus the remainder is
nonnegative on (0,1). Integrating FCS12 under pi, using E_pi t=r,
gives B>=m log r. Equations FCS11--12 prove FCS9. Interchanging the
endpoints proves the other ordering. Zero values follow by the usual
positive approximation; in the stable observation application j,j'
are already strictly positive.

For one phase or spatial direction D, use the convention

    D_D(rho)=(1/2)int dz int nu_sigma(dw)
                      (rho'-rho)(log rho'-log rho).

If j(omega,z)=K(z-Y(omega)) for a fixed probability kernel K, integration
of FCS10 over z,w gives

    (1/2)int B =D_D(K)-D_D(rho).                          (FCS13)

No coefficient factorization or binary-label substitution is used.
The kernel entropy production appears in full.

## 4. The actual focal process has a scalar stable clock

Fix the eventual physical terminal T. On 0<=s<=T define

    Y_s^T=X_s+(T-s)V_s.

Kinetic integration by parts, with the actual original velocity, gives

    dY_s^T=(T-s)dV_s,        Y_T^T=X_T.                   (FCS14)

There is no continuous transport drift in Y^T. At s<T a physical mark
w becomes the spatial mark u=(T-s)w. Stable homogeneity and increment
evenness give its actual projected compensator

    a_T(s) q_s(omega,u/(T-s)) nu_sigma(du)ds,
    a_T(s)=(T-s)^sigma.                                 (FCS15)

The row inside the deterministic factor still lies in [lambda,Lambda]
and is even in u. The change of a symmetric truncation radius contributes
zero drift, including when sigma<=1. At the single endpoint s=T the
factor is zero and its value is immaterial.

Thus Y^T is a d-dimensional drift-free stable-like martingale with
the exact deterministic clock

    U_T(s)=int_0^s (T-u)^sigma du,
    U_T(T)=T^(sigma+1)/(sigma+1).                         (FCS16)

One may use a deterministic inverse clock on [0,T), but it is not
necessary. All estimates below are written in the original physical
time and pass continuously through T. No conditional spatial density,
or common projected Markov row for two colors, is presumed.

Freeze s,h and put

    rho(s,h,z)=E p_h(z-Y_s^T),
    A(s,h,z,u)=E[q_s(omega,u/(T-s))p_h(z-Y_s^T)]/rho.

The original latent probability space is held fixed at this s.
The effective coefficient is bounded between lambda and Lambda.
Testing the full smoothed forward equation with log rho gives

    partial_s Ent(rho)=-a_T(s) J_A(rho),

where J_A is the paired physical coefficient entropy production.
FCS9--13, now in the spatial dimension d and with D the identity, yield

    J_A(rho)
       >=lambda D(rho)
          -(Lambda-lambda)[D(p_h)-D(rho)]
        =Lambda D(rho)-(Lambda-lambda)D(p_h).             (FCS17)

For the ordinary stable semigroup,

    partial_h Ent(rho)=-D(rho),
    D(p_h)=q_d/h.                                       (FCS18)

The second identity follows from p_h(z)=h^(-d/sigma)p_1(z/h^(1/sigma))
and its exact entropy chain rule. Consequently

    partial_s Ent(rho)-Lambda a_T(s)partial_h Ent(rho)
           <=(Lambda-lambda)a_T(s) q_d/h.                (FCS19)

The favorable coefficient is Lambda, not just lambda, precisely because
the output part of the exact joint information cost was retained.

Use the decreasing characteristic

    h(s)=h+Lambda int_s^T a_T(u)du.

Integration of FCS19 gives the exact comparison

    Ent(p_h*Law(X_T))
       <=Ent(p_(h+Lambda U_T(T))*Law(X_0+T V_0))
          +theta_e q_d log((h+Lambda U_T(T))/h).          (FCS20)

The incoming stable density bound gives

    Ent(p_H*nu)<=log||p_H||_infinity
               =log||p_1||_infinity-q_d log H

for ANY initial probability nu, where H=h+Lambda U_T(T). Therefore

    Ent(p_h*Law(X_T))
       <=log||p_1||_infinity
          -(lambda/Lambda)q_d log(h+Lambda U_T(T))
          -theta_e q_d log h.                           (FCS21)

For T in [a,b], the enlarged age H is bounded above and bounded away
from zero, proving FCS2. The uniform beta moment of X_T and the stable
noise bounds the negative entropy, proving FCS3.

The same positive-height regularization and distributional
characteristic argument as Section 2 applies to FCS19. In the spatial
case the ordinary stable kernel also has the familiar bounded
weighted derivatives needed to pass every full mark integral. The
reference can be added as delta p_h*g with one disjoint latent copy
whose coefficient is lambda. The exact joint identity is then retained,
with mass 1+delta. At fixed positive h the physical error is delta
times a bounded weighted-L1 stable operator applied to g, and its
logarithmic pairing tends to zero. This avoids altering the posterior
identity while regularizing the logarithm.

## 5. Exact conversion to spatial cell entropy

Let N have density p_1, independently of W=X_T. With r=h^(1/sigma),

    I(W;W+rN)
      =d log(1/r)-Ent(p_(r^sigma)*Law(W))+Ent(p_1).        (FCS22)

All differential entropies here are finite by the bounded observed
density and the moment reference. FCS2 gives

    I(W;W+rN) >=(lambda/Lambda)d log(1/r)-C.              (FCS23)

Put J=floor(W/r), componentwise, and R=W/r-J in [0,1)^d. The chain rule
and the fact that J is a function of W give

    I(W;W+rN)<=H(J)+I(W;W+rN |J)
             =H(J)+I(R;R+N |J).                        (FCS24)

The last conditional information is uniformly bounded. At every
conditional J, the input R lies in the same unit cube; the output
R+N has a uniformly bounded gamma moment for any 0<gamma<sigma.
Relative entropy against c exp(-<z>^gamma) bounds its differential
entropy above uniformly, whereas the noise differential entropy is
fixed. This proves I(R;R+N |J)<=C and therefore FCS4.

The fixed-r lattice entropy is finite from the moment assumption:
compare its probabilities with normalized weights
(1+|rj|)^(-d-gamma), whose normalizer is at most C r^(-d);
the cross-entropy is paid by a spare positive moment. Thus no
infinity-minus-infinity chain rule is being used.

The same argument can be applied after retaining an initial/source
history for which FCS1 holds conditionally. For compact or point
conditional starts its constants are uniform after a Galilean
translation. Such conditioning does not provide a common projected
row between different colors; it only supplies the same inequality
for each individual conditional law.

## 6. Historical comparison and unresolved use

FHB, research/2026-11-04-window/regularization_full_latent_entropy_deficit.md
(d8ca15327aefd82c61e24dd55f8010a4d5d8e2a0), and its independent audit
(7d81efd69e931aa71e4e11e5af39d04ba1f07938) already establish the
full-source Hilbert comparison and the integrated phase deficit.
UPI v2 explicitly records that recovered provenance. FCS7--8 concern
the additional characteristic deduction from that inequality.

NPI, research/2026-11-05-native-overlap/notes/
krylov_actual_matched_scale_projected_integrability.md
(8f253e6845910542919432df4178cb391db77fa5), gives an actual
time-integrated, Gaussian-observed projected entropy bound with slope
2d/(1+sigma) in spatial log-resolution. It uses a determinant-weighted
kinetic current and has a different observation, weighting and stopping
scope. FCS2 is pointwise-time, full unweighted-law, isotropic-stable
observation with slope (1-lambda/Lambda)d; neither result erases the
other's scope. NFI (929e24ea5cae006c57b09ac67152d2c556bfd95d) already
warns correctly that a projected entropy ceiling cannot replace the
Q/h full-source information payment in the oblique phase identity.

CPC, research/2026-11-01-window/lower_activity_clock_conditional_power_concentration.md
(02a568f49db741bb2f562391accbba6432551f05), already gives uniform
positive power small-ball bounds for scalar focal projections, even
after its specified finite outer-clock conditioning and with only a
small-mark lower floor. FCS requires the full lower floor and proves
a different explicitly d-dimensional Shannon coefficient. It does not
supersede CPC's stronger small-ball, antiatomic, or retained-clock scope.

STC, research/2026-11-01-window/lower_activity_stable_singular_terminal_construction.md
(2f8cbf2760559d6748103b552b29e356fe60413d), gives an actual common-field
stable-comparable law whose spatial distribution is singular at one
chosen terminal time. Its construction is compatible with FCS2--4.
CST (c728c80f9703dc81d8cc67c0ff11a2c7fb067103) further shows all incoming
laws in that particular construction can share a common singular
reference and still enjoy backward smoothing. Forward concentration
and backward Holder regularity must remain distinct.

Finally, the focal process does not usually close under ONE common
coefficient for two original kinetic colors. Conditional averaging of
q given Y^T can depend on the color through the hidden phase/history
posterior. Applying a nonkinetic theorem separately to those two
different effective rows cannot yield a common overlap measure.
FCS deliberately uses the complete latent coefficient in each estimate.

The outstanding target obligation is still a same-law, same-source
binary/spatial mixing estimate with the genuine kinetic chronology,
or another valid full classical proof mechanism. A strict Shannon
coefficient does not discharge that obligation.


Revision/audit binding: exact v1 is preserved at
../versions/fourier_characteristic_entropy_bounds_and_focal_spatial_information_v1.md
with blob 820d0e36331f650f21af7e331c415e7608c0bf29. Its independent audit
is ../audits/native_audit_characteristic_entropy_and_focal_spatial_information.md,
blob 2537ac680d59385e0b5cbe7311e489b9e1d3c025, verdict NO_GAP_FOUND
with the explicit invariant-coordinate clarification made in this v2.
No mathematical statement or other proof step changed.
