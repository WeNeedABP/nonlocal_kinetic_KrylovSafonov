# Independent audit of small-power collision absorption

Date: 2026-10-30. Reviewer: /root/label_geometry.
Reviewed file: root_small_power_collision_and_age_damping.md.
Frozen reviewed blob: 9049a156642f66b28d3d985ee4168bdec4721153.
Verdict: NO_GAP_FOUND in PCE1--PCE10 and the stated remaining obligations.

## 1. Signed collision algebra and the epsilon factor

For H_p=int m r^p, differentiation against the two forward collision
operators gives exactly

    p int n L_n r^(p-1)+(1-p)int m L_m r^p.

Adding/subtracting L_m in the first term leaves the nonpositive
common-row convex-perspective dissipation and the stated different-row
remainder. This only needs nonnegative jump rates, not symmetry between
source and receiver states. The observed rows remain even in the
increment, so the remainder has its centered second-difference formula.

With epsilon=p-1, the Hessian identity

    D^2 r^epsilon=r^epsilon
       [epsilon D^2 log r+epsilon^2 grad log r tensor grad log r]

and the relative log-score bounds give the O(epsilon) small-mark estimate.
The relative value of r^epsilon stays uniformly bounded along a segment
of length R. For large marks the mean-value bound for exp(epsilon u)
retains the same epsilon factor. The conservative shift exponent
2(d+3)epsilon in PCE3 is valid because both priors have a polynomial
shift ratio. PCE4 makes that exponent at most sigma/4, so the radial
integral is bounded uniformly over its entire epsilon range. Thus C0
in PCE5 can indeed be chosen independently of epsilon there.

At finite even mark cutoffs the common-row sign is exact. Small-mark
passage is paid by the centered quadratic bound; the large-mark
remainder is integrable by the stated tail threshold. The cap pays H_p
and the common-row large-mark term. No coefficient derivative enters.

## 2. Age equation, source signs and the initial trace

The recent source (S0-n)/h produces exactly

    (p/h)int S0 r^(p-1)-(p/h)H_p.

The old nonnegative source produces (1-p)int S r^p<=0. The transport
term is p(p-1)int(K-rJ)r^(p-1).grad_x log r, with the original velocity
currents. This agrees with differentiating the perspective directly.

The common IMO scale contribution is favorable for the same convex
perspective. At R(h)=h^(1/sigma), C0 epsilon<=1/2 absorbs the collision
remainder into half the exact pH_p/h damping. All thresholds allow a
strictly positive structural epsilon at every 0<sigma<2.

The cap gives H_p<=L h^(-epsilon). Therefore

    h^(p/2)H_p<=L h^((1-epsilon)/2)->0

for p<2, as claimed. A compact physical-time trace bounded by
C h^(-epsilon) is integrable against the same age weight and contributes
O(h^(1-epsilon)) after division by h^(p/2). Spatial boundary terms must
still be retained or exhausted using the paid GMS moments; the reviewed
statement does not silently discard them.

## 3. Fixed-source power estimate

HSC's pointwise envelope r<=q_h exp(U_R), with
int S0_R exp(2theta U_R)<=C, implies for every 0<epsilon<=theta

    int S0_R r^epsilon
       <=(int lambda0 q_h^(2epsilon))^(1/2)
                            (int S0_R exp(2epsilon U_R))^(1/2).

Jensen for the concave power 2epsilon and lambda0<=A0 m give precisely
the displayed C_epsilon[N_h(E)]^epsilon bound. This needs no recent
conditional probability on q_h=0; the power test there is zero. At a
fixed h,R the capped function r^epsilon is bounded and continuous, so
HSC7 gives the legitimate base-observation limit.

TSE, independently audited in geometry_audit_transverse_source_escape.md,
now supplies the separately stated fixed transverse source and N_h(E)
<=C h. Thus the conditional consequence in PCE4 is concretely available:
its positive power birth term is O(h^(epsilon-1)), integrable at zero.
This does not pay the spatial gradient in PCE8.

## 4. Optional integrated Holder improvement of the tail threshold

The conservative pointwise theorem above is already sufficient. The
following integrated refinement independently explains why a smaller
tail exponent can also be used.

Let k=d+3 and a=|w|/R. The IMO kernel has the exact shift comparison

    p_R(y+w)/p_R(y)<=(1+a)^k=:K,

and its reverse. This follows from the triangle inequality applied to
the vectors (R,y) and (0,w). Every positive convolution inherits it.
Consequently |log(r(z+w)/r(z))|<=2k log(1+a).

Writing p=1+epsilon and shifting only velocity, Holder gives

    int n(z)r(z+w)^epsilon dz
      =int m(z)r(z)r(z+w)^epsilon dz
      <=H_p^(1/p)[int m(z)r(z+w)^p dz]^(epsilon/p)
      <=K^(epsilon/p)H_p.                           (APC1)

The last step uses m(z-w)<=K m(z) after changing variables. Thus

    int n |r(z+w)^epsilon-r(z)^epsilon|
      <=2k epsilon log(1+a)[K^(epsilon/p)+1]H_p.     (APC2)

The same estimate handles the other half of the centered difference.
It remains valid against an arbitrary bounded signed row difference
after taking its absolute value. The large-mark integral is therefore
finite whenever

    epsilon(d+3)/(1+epsilon)<sigma,                 (APC3)

and uniform on a range bounded away from that threshold. The stronger
condition epsilon(d+3)<sigma is certainly sufficient. This refinement
uses the signed split and an integrated Holder estimate; it is not a
false pointwise improvement of the two-prior shift ratio.

## 5. Scope of this audit

The audit pays the collision, fixed-source small-power test, age damping
and weighted initial trace exactly as stated. It does not bound P_p,
justify a spatial heat trajectory with a uniform source bound, turn a
finite second-moment matrix into a local diffusion generator, or import
a posterior-matrix theorem without its hypotheses. The original target
and the unblurred spatial transport obligation remain open.
