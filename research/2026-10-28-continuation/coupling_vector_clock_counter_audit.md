# Independent audit of nondegenerate vector-clock Fourier smoothing

Date: 2026-10-28. Reviewer: `/root/l1_countertest`.
Candidate: `coupling_nondegenerate_vector_clock_fourier.md`, inspected
at blob `e4dc994a18a98c4db37116d5db18882132f04d07` and the updated blob
`d2c2767aaffa207150a5a540854c49a80cc118ef`.
Verdict: **NO_GAP_FOUND**. The updated source explicitly includes the
harmless parameter choice eta<rho reconstructed below.

The complete VCF and NMC notes were read, together with NDF2--NDF6 and
the independent NDF audit. This is an independent reconstruction of
the vector extension and its clock identities. It does not certify
the separate original-classical failure-family/clock-plane interface
or assert a Holder conclusion from VCF alone.

## 1. Boundary shell: original-law exit loss

If dist(v,partial B_R(v_*))<=Ar and r<R/(2A), then |v-v_*|>R/2,
so the outward unit radial vector is defined. The proposed receiver
center has distance at least R+3r from v_*; its radius-r ball is
therefore strictly outside D. A source in B_r(v) is within (A+5)r of
every receiver. The finite constant receiver density in VCF2 is
dominated by the actual jump density and has rate q=c_A lambda_0 r^-sigma.

Stopping velocity after its exit JUMP preserves the upper-bound
maximal estimate: its compensator is the original even compensator
multiplied by the predictable indicator of the pre-exit time interval.
No coefficient outside D is needed. In a killed-family formulation one
may retain the exit receiver before sending the path to the cemetery;
its distribution is specified by the given kernel.

Choose h_0=kappa_0 r^sigma so that the stopped maximal-deviation
probability at scale r is at most one quarter. If the exit probability
by h_0 is below one quarter, then at every earlier time the probability
of being alive and within r of v is at least one half. On that event
there has been no earlier selected receiver, because such a receiver
would already have killed the path. First-selected-jump compensation
therefore gives exit probability at least qh_0/2. Otherwise it is
already at least one quarter. The uniform loss is

    delta_boundary=min(1/4,c_A lambda_0 kappa_0/2)>0.

This uses no drift claim for a channel-removed process. Reducing
kappa_0 if necessary places this exit-loss interval inside the common
Fourier block. Subsequent killing can only decrease total mass.

## 2. Interior vector loop and phase errors

For e=xi/|xi|, the covector g=DF(v)^T e has |g|>=d0. Thus
alpha=g/|g|^2 has norm at most 1/d0 and e dot DF(v)alpha=1. The loop
v+r alpha ell_0 begins and ends at v, has rescaled Lipschitz constant
at most 1/d0, and stays within r/d0 of v. The two ramps of ell_0 have
total area one and its plateau has area pi-1, so integral ell_0=pi.

With r=|xi|^(-1/(1+sigma)), the linear Taylor term in the phase is
exactly pi. The second-order remainder is bounded by

    |xi| r^sigma (D2/2) r^2 |alpha|^2 integral ell_0^2
        <= D2 L0 r/(2d0^2).

The argument uses only derivatives at the starting v and the Hessian
bound along the loop; it does not differentiate the chosen alpha.
It works uniformly for every e in S^(m-1), including m<d.

NDF4 applied after stable scaling gives positive structural mass in
each eta*r tube. Its phase deviation is at most D1 eta L0. Choose
rho first, then eta<rho sufficiently small. This additional explicit
inequality ensures every terminal loop velocity lies in B_(rho r)(v),
as required by NDF3. The common continuation, killed on exit from
B_(3rho r)(v), contributes phase error at most
3D1 kappa rho^(1+sigma). Both tube and continuation errors can jointly
be made below 1/8.

The boundary-layer constant A>1/d0+eta+3rho+1 keeps every retained
loop and continuation inside D for the interior starting points.
Choosing r_0 last pays both the domain constraint and the O(r) Taylor
error. The common terminal-velocity measure is therefore exactly the
one furnished by NDF3, of uniformly positive mass theta_*; it need
not have a Lebesgue density.

After trimming the two positive path portions to that common marginal,
their central phases are opposite up to 1/8. The two individual phase
errors each cost at most theta_*/8, and the central mismatch costs
theta_*/8. The positive remainder has mass at most 1-2theta_*. This
gives precisely the displayed contraction

    1-(2-2/8-1/8)theta_*<1.

## 3. Composition, scaling, and Fourier inversion

The velocity family is a common consistent time-inhomogeneous strong
Markov family. The killed additive-functional complex kernels therefore
compose on terminal velocity. Their total-variation operator norm is
submultiplicative. Boundary and interior estimates give one common
contraction on every block of length L r^sigma, uniformly in its
starting time and state. Iteration, with the final partial block paid
by one, yields the exponent |xi|^(sigma/(1+sigma)).

Every scale change preserves the stable bounds in the rescaled velocity
kernel. Dependence on lambda_0 and Lambda_0 remains in the structural
constants; no unrecorded normalization of F is used. Translation of
the ball center and addition of a constant vector to F merely translate
the velocity coordinate or insert a unit complex phase, respectively.
They do not affect any estimate.

For each positive elapsed clock time the exponential Fourier bound is
integrable against every polynomial outside the fixed frequency ball.
Inside that ball the characteristic function of the killed subprobability
is bounded by one. Fourier inversion gives the claimed smooth density
in all m additive coordinates. Arbitrary initial additive positions
insert unit phases, and initial-velocity mixtures preserve the uniform
bound.

## 4. Uniform large-drift constants and clock formula

On |v|<R and |c|>=2R, put s=c/(c+v1). Then 2/3<=s<=2. For

    DF_c = [[-s^2,0],[-s^2 v_perp/c,s I]],

the diagonal block norm is at most four and the off-diagonal norm is
at most two, giving ||DF_c||<=6. Its inverse is

    [[-s^-2,0],[-v_perp/(s c),s^-1 I]].

The diagonal block norm is at most 9/4 and the off-diagonal norm at
most 3/4, so ||DF_c^-1||<=3. Consequently |DF_c^T e|>=1/3 for every
unit e in R^d. These bounds hold also for c<0.

Writing F_c=s Jv gives the exact Hessian estimate

    ||D2F_c|| <= |s''| R+2|s'|
        <=16R/c^2+8/|c|<=16/|c|<=8/R.

Thus every constant required by VCF1 is uniform as |c| grows. The
time-change factor s lies in [2/3,2], preserving evenness, absence of
symmetric drift, and stable bounds [2lambda/3,2Lambda].

For X'=V and an original coefficient depending only on X1+c t and V,
the clock z=t+X1/c satisfies dz/dt=1+V1/c>0 before the velocity exit.
Predictable time substitution gives ell_c(z,v,w)=s k(cz,v,w). The
coordinate U=(-X1,X_perp) at inverse time has derivative
(-s v1,s v_perp)=F_c(v), exactly as stated. There is no hidden dependence
on perpendicular positions in this velocity continuation. Such a
dependence would invalidate the common Markov kernel used in the proof.

NMC4's deterministic comparison extends to vector position because the
stopped vector path is R-Lipschitz. Its initial first-coordinate bound
controls the time discrepancy; the same discrepancy bounds every
coordinate error by R times that discrepancy. The claimed convergence
therefore follows under the explicitly stated joint stopped-law and
exit-time assumptions. VCF does not assert these assumptions by itself.

## 5. Finite drift and scope

When 0<m<c+v1<M, the map
F(v)=(1/(c+v1),v_perp/(c+v1)) has the displayed smooth inverse on its
image. On each compact velocity ball in this slab its derivative,
inverse derivative, and Hessian have finite bounds. Applying the
already checked vector theorem therefore gives smooth killed arrival
laws in (physical time,perpendicular position).

The remaining stopped-limit, label-on-clock-plane and overlap
obligations are genuine and are explicitly retained in VCF4. No
unrestricted spatial-coefficient theorem follows from this audit.
