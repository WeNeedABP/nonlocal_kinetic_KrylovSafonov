# Independent audit of FCS26 physical-time and focal spatial entropy

Date: 2026-11-16 UTC. Auditor: /root/native_information.
Candidate: ../notes/fourier_characteristic_entropy_bounds_and_focal_spatial_information.md,
version 1, frozen blob 820d0e36331f650f21af7e331c415e7608c0bf29.
Verdict: **NO_GAP_FOUND in the stated auxiliary theorem**, with the
minor characteristic-coordinate wording correction recorded below.
This is not an audit of a density, overlap, packing-dimension upgrade,
or target Holder theorem; none is asserted by the candidate.

## 1. Scope and inputs actually checked

I read the entire frozen candidate and reconstructed FCS5--24. I had
previously read the complete UPI v1 and audited its common latent
posterior, retained density dissipation, weak-law passage and exact
auxiliary entropy chain. That audit is
native_audit_universal_posterior_entropy_deficit.md, frozen
f9146997b0d61ee2f5b8f19da4e68c7e36918fcf. I subsequently read full FHB,
research/2026-11-04-window/regularization_full_latent_entropy_deficit.md,
blob d8ca15327aefd82c61e24dd55f8010a4d5d8e2a0, including its historical
full-source mechanism. UPI's reconstruction is not treated as a newly
established main entropy theorem. UQC v1's quantization argument was
also independently reconstructed in the existing UQC audit.

The candidate assumes an EXISTING conservative kinetic semimartingale,
with exact X'=V, no continuous velocity martingale part, zero symmetric
drift, and a full predictable original-even stable multiplier between
lambda and Lambda. All statements below retain that law, its full mark
tails, and its entire latent history. No Borel existence theorem or
common projected Markov row is inferred.

The fixed sub-stable moment beta<min(1,sigma) is enough. Conditional
large-jump counting and the compensated small-jump L2 maximal bound
give the usual path-supremum tail; integrating it gives the beta
moment. No first velocity moment is needed. This also gives uniform
moments of X_T and of X_0+T V_0 on bounded physical horizons.

## 2. Phase characteristic: signs, faces and pointwise representatives

The inherited inequality is

    E_t+(c0+K) D_h <=K Q/h,     E_h=-D_h.

Thus, for c=c0+K>0,

    E_t-c E_h <=K Q/h.

On the characteristic h(u)=h+c(t-u), its derivative is -c. The
fundamental theorem gives exactly

    E(t,h)<=E(s,h+c(t-s))
            +(K/c)Q log[(h+c(t-s))/h].

The incoming entropy is at the larger auxiliary age. There is no
discarded final physical entropy, and there is no positive entropy
term to be moved across the inequality in the wrong direction.

For t>=a>0, delta=min(a/2,1/(4c)) and s=t-delta are admissible. If
h<=1/2, then h+c delta<=3/4 and h+c delta>=c delta>0. The kernel
L-infinity bound therefore controls the incoming entropy uniformly.
For larger h it controls the desired entropy directly. The negative
part is uniformly bounded by a moment reference, giving FCS8 and its
positive-entropy version at EVERY buffered physical time.

Here is the needed representative argument. At fixed positive auxiliary
heights, the marginal laws are narrowly continuous, because their
compensators have no deterministic atoms and the kinetic coordinate
is continuous. Translating a fixed probability density is continuous
in L1; coupling or a tightness approximation then makes convolution
continuous in L1. It is pointwise continuous as well. The densities
have a common upper bound. On compact spatial sets, r log r is
uniformly continuous on that bounded range. Outside a large ball,
positive entropy is bounded by a constant times tail mass. For the
negative part use a reference c exp(-<z>^gamma), with gamma<beta;
the spare beta moment makes the gamma-moment tails uniformly small.
This proves the asserted joint continuity of E for h>0.

The inherited weak inequality is distributional on every positive-height
rectangle. To straighten it, explicitly set

    F(t,k)=E(t,k-c t).

Then partial_t F=(partial_t-c partial_h)E. Mollifying this continuous
distributional subsolution on a compact interior rectangle, integrating
the smooth inequality on a line k=constant, and taking the mollification
limit gives the characteristic inequality for every interior endpoint.
Continuity supplies the physical endpoints.

**Minor wording correction:** the candidate says “pulling back under
(t,h)->(t,h+ct).” The invariant coordinate is indeed k=h+ct, but the
actual pullback function is the F just displayed. Reading its arrow
literally as a pullback would reverse the sign. The author has agreed
to make this explicit in a wording-only revision. FCS6--8 and the
written characteristics themselves have the correct sign.

## 3. The sharp pair inequality is valid at the full latent level

Put R=Lambda-lambda. With rho'>=rho, r=rho'/rho and
m=E(j-j')_+, the same latent coefficient q at both output points gives

    E[q(j'-j)]>=lambda(rho'-rho)-R m.

This uses q>=lambda on the positive part of j'-j and q<=Lambda on
its negative part. It does not compare coefficients evaluated at two
different original states.

Under pi=j dP/rho, put t=j'/j, so E_pi t=r. For
phi(t)=(t-1)log t, phi''=1/t+1/t^2>0. The tangent remainder at r
minus log r (1-t)_+ is nonnegative. On t>=1 this is convexity. On
0<t<1 its derivative is

    log t-1/t+1/r<0,

and at t=1 its value is (r-1)^2/r. Hence it is nonnegative there too.
Integrating the remainder and using E_pi(t-r)=0 proves

    B=rho[E_pi phi(t)-phi(r)]>=m log r.

Multiplication of the coefficient lower bound by log r and this last
comparison give

    (rho'A'-rho A)log(rho'/rho)
       >=lambda(rho'-rho)log(rho'/rho)-R B.

Exchanging endpoints handles rho'<rho. The entropy chain identity is
exact:

    B=rho' KL(pi'||pi)+rho KL(pi||pi').

For j(omega,z)=K(z-Y(omega)), integration in z and the physical mark
leaves D_D(K)-D_D(rho). The law of the ENTIRE latent source remains
inside the posterior. A binary-color information substitute is neither
used nor justified by this argument.

## 4. Focal dynamics and the terminal degeneracy

For fixed terminal T, integration by parts for the deterministic
continuous factor T-s gives

    d[X_s+(T-s)V_s]=(T-s)dV_s.

The X' term cancels the derivative of T-s exactly. There is no continuous
quadratic-variation term. A velocity jump w becomes u=(T-s)w. The
isotropic stable Levy measure transforms as

    nu_sigma(dw)=(T-s)^sigma nu_sigma(du).

The transformed multiplier q_s(omega,u/(T-s)) remains bounded and even.
Changing a symmetric truncation radius produces an integral of an odd
function on a finite symmetric annulus, which is zero. Thus no hidden
drift is introduced at sigma<=1 or sigma>=1.

The deterministic activity is a_T(s)=(T-s)^sigma and its total clock is
U_T(T)=T^(sigma+1)/(sigma+1). Its degeneracy at the SINGLE endpoint T
does not remove this positive accumulated time. The proof does not
need an inverse clock at T. Work first up to T-epsilon; the original
cadlag velocity paths are bounded on a compact time interval and X is
continuous, so Y_s^T=X_s+(T-s)V_s tends to X_T as s increases to T.
The moment and positive-height entropy continuity above then pass the
bound through the endpoint. No terminal density is assumed.

History dependence is harmless in the displayed convolution equation.
At each physical s, the latent variable is omega on its original
probability space, not merely Y_s^T. Thus the numerator at output z is

    E[q_s(omega,u/(T-s)) p_h(z-Y_s^T(omega))].

When z is shifted to z+u, the SAME random coefficient appears. This
is exactly the hypothesis of the pair inequality. The projected
effective coefficients need not coincide for two colored populations.

Pairing the even physical mark gives partial_s Ent(rho)=-a_T J_A.
The pair estimate and exact information cost yield

    J_A>=lambda D(rho)-R[D(p_h)-D(rho)]
       =Lambda D(rho)-R D(p_h).

The coefficient Lambda is correct: it includes the RETAINED output
dissipation from the information identity. Ordinary stable scaling and
the exact auxiliary entropy chain give D(p_h)=d/(sigma h). Therefore

    E_s-Lambda a_T(s)E_h<=R a_T(s)d/(sigma h).

The characteristic ending at (T,h) is
h(s)=h+Lambda int_s^T a_T(u)du. Integrating gives precisely FCS20,
with coefficient R/Lambda=1-lambda/Lambda. This is the favorable sharp
coefficient claimed by the candidate; no first-leg interpolation cost
has entered the spatial argument.

## 5. Weak physical chain and all finite terms

At h in a fixed compact positive interval, ordinary stable kernels have
the first and second derivative and translation estimates needed here.
For example, the L1 norm of a centered second difference is bounded by
C min(|u|^2,1), with the constant allowed to depend on that height
interval. Its full stable-mark integral is finite. Convolution therefore
puts the focal weak forward equation in L1 with an integrable time
derivative. The entire latent mark coefficient is still bounded by
Lambda, so no finite coefficient factorization is necessary.

To regularize logarithms while preserving the exact posterior, add
delta p_h*g on a disjoint latent label, with its assigned coefficient
lambda, where g=c exp(-<z>^gamma), gamma<beta. The joint kernel
information now has total mass 1+delta. Because this extra latent
source is stationary in physical time, the discrepancy in the physical
equation is exactly -delta lambda a_T(s)L(p_h*g). Its sign is immaterial;
it is a controlled error, not a discarded source.

On a positive-height interval p_h*g>=c_h g. Hence
|log(rho+delta p_h*g)| is bounded by C_h+|log delta|+<z>^gamma, apart
from a harmless bounded positive part. The stable operator has finite
weighted L1 norm with that gamma weight: gamma<sigma controls the full
large-mark tail and second differences control the origin. Its error
pairing is therefore O(delta[1+|log delta|]), uniformly on a fixed
physical interval. Removing the regularization gives the stated weak
entropy inequality.

The auxiliary chain E_h=-D(rho) is the usual convolution chain. One
can retain the same reference, use the joint convexity and homogeneity
of (a-b)(log a-log b), and then dominated convergence on compact h
intervals; this is the same exact-chain argument reconstructed in the
UPI audit. Finiteness is also visible from D(rho)<=D(p_h), the kernel
mixture inequality. Thus there is no infinity-minus-infinity use in the
joint-minus-output formula.

The spatial characteristic coefficient Lambda a_T is continuous. Its
invariant coordinate is k=h+Lambda U_T(s), so the same continuous weak
subsolution argument applies. The forcing integral is finite at any
terminal h>0. The incoming height H=h+Lambda U_T(T) is bounded away
from zero when T>=a>0. Applying Ent(p_H*nu)<=log||p_H||_infinity gives

    Ent(p_h*Law(X_T))
      <=log||p_1||_infinity
        -(lambda/Lambda)(d/sigma)log H
        -(1-lambda/Lambda)(d/sigma)log h.

This is FCS21 and implies FCS2 uniformly on the stated buffered times.
The moment reference pays the negative entropy, proving FCS3.

## 6. Exact spatial marginal and quantized information

The terminal marginal in the preceding calculation is exactly X_T,
because Y_T^T=X_T. No estimate of an unknown conditional velocity
entropy is used. With r=h^(1/sigma) and independent N~p_1,

    I(X_T;X_T+rN)=d log(1/r)-Ent(p_h*Law(X_T))+Ent(p_1).

Both differential entropies are finite. Hence FCS2 supplies the lower
coefficient (lambda/Lambda)d in log(1/r).

For J=floor(X_T/r) and R=X_T/r-J in [0,1)^d, conditioning on J and
using translations and the common nonzero scale gives

    I(X_T;X_T+rN|J)=I(R;R+N|J).

Every conditional R has the same bounded support. A sub-stable moment
reference bounds the differential entropy of R+N above uniformly,
while the noise entropy is fixed. Thus this conditional information is
at most a structural constant. The information chain rule then gives
I(X_T;X_T+rN)<=H(J)+C. Finite H(J) follows by comparison with the
normalized lattice weights (1+|rj|)^(-d-gamma), using the spare moment.
This proves FCS4 at every T>0, with no average over physical time.

For an initial/source history under which FCS1 holds conditionally,
the argument is the same on that regular conditional law. Translation
and a Galilean change remove a point start, so compact or point starts
give the indicated uniform constants. A general history may have
history-dependent moment constants; it still has the same leading
entropy coefficient. This is an individual-law statement and does not
identify a common projected row or common overlap measure.

## 7. Verdict boundary

The complete focal entropy and quantized-information theorem is
supported, including the coefficient 1-lambda/Lambda, terminal clock
degeneracy, history dependence, full tails and positive-time passage.
The only requested correction is explicit notation for the already
correct characteristic coordinate in Section 2. The author can cite
this audit for a wording-only revision preserving the mathematics.

Neither FCS2 nor FCS4 by itself yields uniform entropy, an actual
spatial density, positive overlap of the two native populations, or
the authoritative Holder estimate. A proposed conditional-history
upgrade to geometric null-set exclusion is a separate theorem and
requires its own complete statement and review.
