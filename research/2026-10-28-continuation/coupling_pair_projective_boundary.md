# Projective boundary matching for the pair-shift Lyapunov problem

Date: 2026-10-28. Author: /root/ihl_audit.
Status: exact algebraic reduction and tail test; no global barrier or
process-level coupling theorem is asserted.
Dependency: `coupling_pair_shift_synchronous_residual.md` (PCS),
blob e11e2f23c4a7406bc63c5767573781c1b118f447.

## PPB1. The two infinite ratio ends must be glued

Write p=1+sigma, beta=1/p, and choose 0<alpha<min(1,sigma).
A reflection-symmetric kinetic homogeneous candidate is

    F(Y,W)=|Y|^(alpha/p) phi(sign(Y)W/|Y|^(1/p)),  Y!=0.

For Y>0 the ratio is z=W/Y^beta. Crossing Y=0 with W<0 passes
from z=-infinity to the reflected chart z=+infinity. Continuity at
every (0,W), W!=0, requires equal leading tail coefficients:

    phi(z)/|z|^alpha -> c>0 at BOTH ends,
    F(0,W)=c|W|^alpha.                                  (PPB1.1)

Suppose the first corrections, with corresponding differentiated
asymptotics, are a_+|z|^(alpha-p) and a_-|z|^(alpha-p).
The right and left Y derivatives at fixed W>0 are a_+|W|^(alpha-p)
and -a_-|W|^(alpha-p). Thus C1 matching in Y requires a_-=-a_+:

    phi(z)=c|z|^alpha+b sign(z)|z|^(alpha-p)
                                  +o(|z|^(alpha-p)).     (PPB1.2)

The resulting boundary derivative is

    F_Y(0,W)=b sign(W)|W|^(alpha-p).

The transport term beta z[alpha phi-z phi'] then equals
b|z|^(alpha-sigma)+o(|z|^(alpha-sigma)), exactly the order of
the velocity-jump terms. The matching condition is a sufficient
smooth asymptotic prescription; it is not a claim that arbitrary
continuous homogeneous candidates automatically have this expansion.

## PPB2. A compact projective coordinate and a smooth radial coordinate

On Y>0 set

    S(z)=(1+|z|^(2p))^(1/(2p)),
    theta(z)=z/(1+|z|^p)^(1/p),
    R=Y^beta S(z)=(Y^2+|W|^(2p))^(1/(2p)).

The coordinate theta ranges over (-1,1), whose endpoints are identified.
For a positive periodic C2 function f on this circle, put

    phi(z)=S(z)^alpha f(theta(z)),   F=R^alpha f(theta).

On Y<0 use the reflected chart from PPB1. This makes F C1 in Y and
C2 in W off the origin. At the glued boundary, if
c=f(1)=f(-1) and d=f'(1)=f'(-1), then (PPB1.2) holds with b=-d/p.
Indeed theta(z)=sign(z)[1-|z|^(-p)/p+o(|z|^(-p))], while
S(z)^alpha=|z|^alpha[1+O(|z|^(-2p))].

Use radial clock d tau=R^(-sigma)dt. Dividing the generator of F by
R^(alpha-sigma), the deterministic part is

    alpha b_0(z) f(theta)+b_1(z) f'(theta),
    b_0(z)=beta z S(z)^sigma/(1+|z|^(2p)),
    b_1(z)=-beta z^2 S(z)^sigma (1+|z|^p)^(-1-1/p).

Both coefficients extend continuously to the glued boundary:
b_0 -> 0 and b_1 -> -beta. Thus no artificial infinite angular
drift appears in this compact coordinate and radial clock.

For normalized velocity mark eta, put z_+=z+S(z)eta and
z_-=z-S(z)eta. The normalized centered increment is

    Q_f(z,eta)=[(S(z_+)/S(z))^alpha f(theta(z_+))
              +(S(z_-)/S(z))^alpha f(theta(z_-))
              -2f(theta(z))]/2.                         (PPB2.1)

PCS's safe residual contribution is at most

    (Lambda-lambda) integral (Q_f(z,eta))_+
                                      |eta|^(-1-sigma)deta.

For a chosen ratio target u, the selected pair contribution is

    (lambda 2^sigma/sigma)
      [(S(u)/S(z))^alpha f(theta(u))
       +(S(2z-u)/S(z))^alpha f(theta(2z-u))-2f(theta(z))]
                                      /|(z-u)/S(z)|^sigma. (PPB2.2)

These are merely PCS under the substitutions w=S(z)eta and
F=R^alpha f. No state-independent normalized residual is assumed.

## PPB3. The exact boundary inequality has no finite-contrast obstruction

Define the finite positive constant

    P_(sigma,alpha)=integral_0^infinity
      (|1+t|^alpha+|1-t|^alpha-2)_+ t^(-1-sigma)dt.

At Y=0 and W!=0, the residual bound is
(Lambda-lambda)c P_(sigma,alpha)|W|^(alpha-sigma).
For a bounded fixed ratio target u=u_0, its physical target tends to
zero at this boundary. The two selected destinations are therefore
(0,0) and (0,2W), with rates lambda 2^sigma/(sigma|W|^sigma).
Together with the transport derivative, the exact safe normalized
boundary expression is

    -d/p +(Lambda-lambda)c P_(sigma,alpha)
                  +(lambda 2^sigma/sigma)c(2^alpha-2).     (PPB3.1)

For fixed sigma,

    lim_(alpha down to 0) P_(sigma,alpha)/alpha
       = integral_(sqrt(2))^infinity
                          log(t^2-1)t^(-1-sigma)dt < infinity.

This follows by dominated convergence, restricting for example
alpha<=sigma/2 to dominate the integrable tail. The positive set
converges to t>sqrt(2); the logarithmic singularity at t=1 lies in
the negative part and causes no problem.

Consequently, for EVERY fixed finite Lambda/lambda, (PPB3.1) is
strictly negative with d=0 once alpha is sufficiently small. The
glued tail therefore supplies no obstruction to a full-contrast
barrier. The unresolved problem is the inequality throughout the
compact projective circle, not its two asymptotic ends.

For comparison, a translated power phi(z)=(1+(z+L)^2)^(alpha/2),
L>0, has the inadmissible correction alpha L sign(z)|z|^(alpha-1).
Its transport contribution is

    (alpha L/p)|z|^alpha+o(|z|^alpha)

at BOTH ends. Stable residual and bounded-target selected terms are
only O(|z|^(alpha-sigma)), so this profile fails for every sigma>0.
It also fails the C1-in-Y boundary matching. This failure concerns
the translated profile, not the policy u(z)=u_0 itself.

## PPB4. Log-radius formulation and a numerical boundary-layer caution

Writing f=exp(alpha psi), the derivative at alpha=0 gives the candidate
logarithmic radius

    log R+psi(theta)=beta log|Y|+H(z),
    H(z)=log S(z)+psi(theta(z)).

On each finite ratio z, its generator in radial clock is the sum of
b_0+b_1 psi', the actual residual integral of the corresponding
log-radius increments, and the selected second difference of H.
This is the appropriate controlled projective Poisson inequality for
a negative logarithmic growth rate. Passing from such an inequality
to a positive-alpha barrier would also require uniform exponential
moment/remainder estimates for the jump increments; it is not automatic.

For a fixed target u_0, the selected term contains H(u_0)-H(z).
It is asymptotic to -log|z|+O(1) at the glued boundary, so the
logarithmic generator is unbounded below there. This is the alpha=0
trace of a nonuniform limit: for every alpha>0 the target contribution
(S(u_0)/S(z))^alpha tends to zero as |z| tends to infinity, whereas
for every finite z it tends to one as alpha tends to zero.

Since |z| is comparable to (1-|theta|)^(-1/p), resolving a fixed
factor drop in this term at small alpha requires a layer of width
comparable to exp(-C p/alpha). A numerical scheme that assigns the
limiting boundary killing to an entire finite grid cell can therefore
create a false positive margin. Midpoint periodic cells or an analytic
integration of this layer are needed even for a credible exploratory
probe. No discretized result in this note is a continuous certificate.
