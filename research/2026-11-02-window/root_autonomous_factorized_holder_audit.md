# Independent audit of the autonomous factorized Holder theorem

Date: 2026-11-02. Reviewer: `/root`.
Verdict: NO_GAP_FOUND in the complete stated proper-class proof.
This is a positive theorem for an additional factorization hypothesis,
not a resolution of the unrestricted saved target.

Frozen inputs read in full:

- `direct_scalar_amplitude_stopped_component.md` (SAC1--8), blob
  `65913204bf8e9679bddf8171b6af0e39ae9e575c`.
- `direct_autonomous_scalar_holder_theorem.md` (ASH1--8), blob
  `8b1f38b52f9fdc8d959d2ff7afd6bc19c1eee23b`.

## Exact audited conclusion

For every fixed d>=1, 0<sigma<2 and 0<lambda<=Lambda, the exact
Euclidean interior Holder estimate in launch_message.txt holds for
the subclass

    K(t,x,v,v+w)=a(v) j(w),

where a is Borel, j is one fixed even Levy density, and the PRODUCT
obeys the original two stable bounds. Constants depend only on
d,sigma,lambda,Lambda. The amplitude may be arbitrarily discontinuous,
and j need not be radial or smooth. The result is for bounded classical
solutions on the original spatial strip with bounded original source.

## 1. The actual process and the legitimate independence

For j=nu the operational process is one isotropic stable Levy path W.
The physical clock integral of 1/a(W) is strictly increasing, with
inverse Lipschitz constants fixed by ellipticity. Time change of the
compensated martingale identity gives exactly the original row a(v)nu.
The spatial integral of W/a(W) gives exactly X'=eps_tr V in physical
time. Only the operational Levy split is independent; no physical
future is frozen after changing a source mark.

The same construction works for a fixed even profile j. Its finite
constant-density channel uses the lower profile bound, and its
residual maximal estimate uses the upper profile bound. No derivative
or continuity of a, j, or the residual path is used.

## 2. A density component with the stopping time included

There are d+1 plateau velocities at the vertices of a large simplex,
followed by a final velocity-reset mark. The first jump time and the
plateau offsets are nuisance variables. For fixed residual path and
jump times, the triangular mark change to plateau offsets and final
receiving velocity has determinant one. The final mark does not change
the accumulated continuous position or physical age.

For each plateau the primitive F_j(u)=integral 1/a(Z_s+b_j) ds is
strictly increasing and bi-Lipschitz. Recovering successive operational
endpoints from the physical durations is triangular. Repeated
one-dimensional substitutions give the lower density lambda^(d+1),
even though later endpoints depend on all previous durations. This is
not an unjustified multivariable derivative of a Borel coefficient.

The duration variables transform to total physical age and d free
variables with determinant one. The spatial endpoint is the simplex
linear map plus an error whose Lipschitz constant is at most C r,
where r bounds the SAME residual path. The simplex size makes this a
contraction-inverse problem on each age slice. Its covering and uniform
Lipschitz bound give the lower spatial measure estimate for arbitrary
Borel targets. Fubini handles Borel targets in (age,position,velocity).

The Poisson density, independent residual good event, duration
substitution and spatial volume factors yield the explicit positive
prefactor in SAC6. Stopping at the actual final channel jump, with the
bounded operational horizon, is a physical stopping time. The event
of no additional channel jumps through that horizon merely exhibits a
submeasure; it does not condition the post-stopping law used in the
martingale identity. Keeping receiving TIME as an output is essential.
A fixed-time transition density is not claimed by SAC.

## 3. Local buffers and the same absolute receiving time

I checked the order of the structural choices in ASH2. First put the
simplex in a fixed inner velocity ball. Then take the operational
horizon small enough that the upper-bound residual radius is a small
fraction of the simplex size. Choose comparable physical target ages,
small initial/target position balls, and a sufficiently small starting
kinetic cylinder. All good paths then stay strictly inside the stopped
half-balls. The bounded stopping age and starting-time width keep ALL
stopping times inside the larger normalization cylinder.

For different starting times the age intervals translate to absolute
receiving intervals with a common positive length. Thus the common
submeasure really samples the same original function at the same
physical time. No initial supremum or independently chosen receiving
time is substituted into the comparison.

## 4. The nonlocal exterior and the entire Holder iteration

An output velocity outside B1 can occur only at an actual exit jump
from a pre-jump velocity in B_(1/2). The stopped compensator therefore
pays its exterior excess by the stable tail integral; the position is
unchanged at this jump. Other exits remain inside the larger
time/position normalization region. This checks the nonlocal boundary
obligation that a simple global-oscillation contraction would miss.

For the nested intervals the normalized exterior excess is exactly

    G_alpha(r)=2(rho^(-alpha) r^alpha-1),  r>1.

Its stable tail integral is

    2 |S^(d-1)| [rho^(-alpha)/(sigma-alpha)-1/sigma],

which tends to zero as alpha decreases to zero. A small structural
alpha and source normalization therefore preserve a strict contraction.
The nested-center displacement sum gives precisely the exterior bound
at every iteration, including velocities outside the initial cylinder.
The normalized source decays by rho^(k(sigma-alpha)). No global bound
of the rescaled functions is falsely held equal to one.

Finally the Galilean pullback keeps the amplitude autonomous in
velocity and keeps the source positions/times in the original domain.
For a fixed profile, j_r(w)=r^(d+sigma)j(rw) has the same profile bounds
at every scale. The kinetic oscillation exponent alpha gives the stated
Euclidean exponent alpha/(1+sigma). Boundedness pays pairs at larger
distance, and the displayed initial normalization restores both norms.

Normalizing a factorized product at one velocity v_* bounds the new
amplitude between lambda/Lambda and Lambda/lambda and the new profile
between lambda nu and Lambda nu. Thus only the ORIGINAL ellipticity
tuple is needed in the proper-class conclusion.

## Remaining scope barrier

If a depends on physical time or position, a changed plateau changes
the physical history inside its clock integrand. The fixed functions
F_j and their uniform triangular substitutions are then unavailable.
For a nonfactorized row there is additionally no single fixed
operational Levy path. Neither extension has been inferred here.
