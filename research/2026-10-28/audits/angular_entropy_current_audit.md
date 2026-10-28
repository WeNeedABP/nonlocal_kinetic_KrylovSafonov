# Current independent reconstruction of angular entropy AE4–AE5

Date: 27 October 2026. This is a mathematical reconstruction inside this model collaboration, not external peer review or formal verification.

## Scope and conclusion

Read the full current sources/angular_entropy.md, the necessary scalar proof in sources/scalar_entropy.md, and the existing angular audit. The prior NO_GAP label was not treated as proof. Independently reopened Hou–Zhang's primary arXiv2410.18614v2, Theorem1.1 and Remark1.3, and reconstructed all new AE4–AE5 steps.

**No material gap found in the stated auxiliary scope:** each existing narrowly continuous global weak probability law for the radius-independent angular class

K(t,x,v,v+w)=a(t,x,v,w/|w|)|w|^{-d-sigma},

with a measurable, lambda<=a<=Lambda, and even angular dependence, has a spacetime density with integral (1+rho)log(1+rho)<=C(d,sigma,lambda,Lambda)(1+T). The initial probability is arbitrary. No small contrast or base regularity is used.

This does not by itself construct a process for measurable coefficients, establish a solution representation, or give a Hölder theorem. Those are separate steps for the root/continuation worker.

## 1. Source interface genuinely matches

Primary source: https://arxiv.org/html/2410.18614v2 . Theorem1.1 gives lower density and upper derivative estimates with the same profile; Remark1.3 explicitly states

t^{1/sigma+1}|grad_x log p_t|+t^{1/sigma}|grad_v log p_t|<=C

for a fixed time-homogeneous Lévy law satisfying its upper/lower and spherical cancellation conditions. The positive constant isotropic coefficient used here satisfies those conditions. No base-variable coefficient result is invoked.

For triangular Phi_h=c int_0^h(1-r/h)psi_r dr, subtracting (c/2)int_0^{h/2}psi_r dr leaves nonnegative shear weights. The extracted law is a constant kinetic stable law at time h/2, reflected in x, with fixed coefficient c/2. Consequently its density k_h satisfies |grad_vk_h|<=C h^{-1/sigma}k_h. Convolution with the remaining probability law and then the prior mu preserves this pointwise derivative inequality by positivity. Thus p_h>0 and

exp(-C|u|h^{-1/sigma})<=p_h(z+(0,u))/p_h(z)<=exp(C|u|h^{-1/sigma}).

This is a global pointwise density-ratio fact for the auxiliary posterior family, not a claim about the unknown forward law.

## 2. Short jumps do not misuse the failed instantaneous comparison

For 0<r<=h^{1/sigma}, AE2 averages a two-edge vertical path through q in B(r theta/2,r/8). Each resulting edge has size in [3r/8,5r/8]. Integrating r produces an increment density bounded above by C|q|^{-d-sigma}, restricted to |q|<=h^{1/sigma}. The endpoint-minimum path inequality pays the edges with ordinary endpoint-weighted energies.

On these short increments only, the auxiliary density ratio above makes p(z)<=C min(p(z),p(z+(0,q))). The ordinary energy is therefore bounded by the isotropic minimum-weight energy N0. The scalar two-shear path L0w=Lr(2w)+L2r(-w), averaged over r in[h/4,h/2], bounds N0 by C F_Bh. Its h-integral is bounded by the single label variance loss <=M^2-m^2.

This is consistent with AE3: no pointwise bound N_theta<=C F_Bh for arbitrary densities or for all jump lengths is being asserted.

## 3. Long jumps use actual information loss, not density comparability

For an added independent noise q and posterior mean btilde given Z+W, direct expansion gives

int p b^2-int(q*p)btilde^2 = int p(z)q(w)|b(z)-btilde(z+w)|^2 dzdw.

Insert the same btilde(z+w) between b(z) and b(z+u), multiply by min(p(z),p(z+u))min(q(w),q(w-u)), and apply the squared triangle inequality. Changing variables z'=z+u,w'=w-u in the second term gives exactly

alpha_q(u)D_u(p,b)<=4(R_prior-R_posterior).

All terms are finite because p is a probability and b is bounded. Tonelli applies to the nonnegative terms.

For ell>h, Phi_ell-Phi_h has weights cr(1/h-1/ell) on(0,h) and c(1-r/ell) on(h,ell), all nonnegative. Thus S_ell=S_h*Q_h,ell. If ell>=4h, the increment exponent contains (c/2)int_{ell/4}^{ell/2}psi_r dr. After kinetic dilation, its density is one fixed strictly positive continuous density. Vertical shifts |u|<=D ell^{1/sigma} become shifts in a compact set. A compact-ball lower bound supplies a uniform overlap. Convolution with remaining noise cannot decrease overlap because min(int f,int g)>=int min(f,g).

For 2^k h^{1/sigma}<=r<2^{k+1}h^{1/sigma}, ell_k=4*2^{k sigma}h gives bounded scaled displacement. The radial mass is ((1-2^{-sigma})/sigma)2^{-k sigma}h^{-1}. Hence

N_long<=C h^{-1} sum_k 2^{-k sigma}(R_h-R_{ell_k}).

The precise identity

int_epsilon^1(R_h-R_Ah)dh/h = int_epsilon^{A epsilon} R_h dh/h-int_1^A R_h dh/h

and m^2<=R_h<=M^2 give an upper bound (M^2-m^2)log A. It remains valid for overlapping intervals. The left integrand is nonnegative, so monotone convergence and Tonelli justify epsilon->0 and summation. The resulting sum sum_k2^{-k sigma}(log4+k sigma log2) is finite for every fixed sigma>0. Auxiliary scales greater than1 are legitimate; no asymptotic value of R_h is needed.

## 4. Continuum angular integration is controlled

For fixed h>0, Q_theta,h=S_h[(a_theta-c)mu] has norms

||Q_theta,h||_1<=M,   ||D_v^j Q_theta,h||_1<=M||D_v^j g_h||_1, j=1,2,

uniformly in theta. The generator's small-radius part uses the second-derivative L1 bound and integral_0^1 r^{1-sigma}dr<infinity; its large-radius part uses mass and integral_1^infinity r^{-1-sigma}dr<infinity. Thus ||A_theta Q_theta,h||_1 is uniformly bounded over the sphere. The latter has finite measure.

For entropy pairings, near0 the product of a Q difference in L1 and a bounded log(1+p_h) difference is O(r^2); far away use mass and bounded log(1+p_h). This proves absolute integrability and Fubini on every h-rectangle [epsilon,1]. No derivative in theta or physical time of a is taken. The characteristic L1 chain rule applies to p_h since its flowed equation has an L1 right side. Joint measurability follows from the measurable kernel and convolution formulas.

A_theta carries half the radial measure on each ray. Translation in z makes the two minimum-weight ray costs equal; therefore the coefficient 1/(4m) multiplying the one-sided N_theta is correct. Integrating A_theta over the full sphere returns A0.

At each fixed physical time and angle, a(t,.,theta)-c is one bounded label held fixed for all auxiliary scales. AE4 gives a universal (h,theta)-integrated error; physical time integration costs only T.

## 5. Entropy rectangle and solution scope

The transport commutator has the correct sign: Fourier transport is partial_t-xi.grad_eta and xi.grad_eta Phi_h=c psi0-(c/h)int_0^h psi_r. Therefore T p_h=int_theta A_theta Q_theta,h+M_hp_h with positive M_h.

The weak-test extension through kinetic cutoffs and the characteristic chain rule avoid a moment hypothesis. In the scalar variance argument, Q_h^2/(p_h+delta) is integrable even on infinite volume because it is bounded by M^2 p_h. Its derivative pairings are L1 for fixed delta,epsilon, and the dissipation is nonnegative; endpoint dominated convergence and dissipation Fatou justify removing delta without requiring a lower bound for p_h.

The physical entropy inequality and -partial_h H(p_h)=E_Bh<=E_Mh yield the same rectangular integration as scalar SE15. Initial smoothed entropy is O(1+log(1/h)), integrable at h0, since the kernel supremum is O(h^{-d(1+2/sigma)}). Scale1 entropy is uniformly bounded; terminal physical entropy is nonnegative. Approximate-identity convergence and convex lower semicontinuity give the asserted spacetime density and entropy estimate.

The finite-radius-shell concentration obstruction is not contradicted: its coefficients depend on jump radius, whereas each angle here uses one fixed label/monotone variance to pay for all radial annuli. The argument is intrinsically nonperturbative in lambda/Lambda but structurally radius-independent.
