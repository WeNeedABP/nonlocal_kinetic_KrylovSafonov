# Independent audit of the layer-cake entropy-current gate

Date: 2026-11-03. Auditor: /root/communication.
Verdict: NO_GAP_FOUND in the explicitly stated scope, reading LCG together
with its fixed-stream scope companion. The actual full-row entropy gate
and the mathematical research target remain unresolved.

## ALC1. Objects audited and the exact qualification

Main note: pairing_layer_cake_entropy_current_gate.md, frozen blob
93a2e1a14c9b11f5b65b015c3963ac207eb4b2a4.

Scope companion: pairing_layer_cake_scope_clarification.md, frozen blob
a1d32a1309eff68d6653dda098b65fe8bf7813f2.

I read both notes completely and independently reconstructed the formulas
below. The companion is necessary when reading the optional two-stream
aside in LCG6: that aside concerns the displayed FIXED streams at velocities
+1 and -1. It makes no universal assertion about every possible
c-dependent phase realization.

Relevant inputs were checked in the earlier independent SAC audit,
communication_audit_signed_age_physical_cancellation.md, frozen blob
f895fb46908ab415709bcc1350a06e2bbed385d3. In particular its moving-test and
unnormalized-entropy qualifications are not new assumptions here.

## ALC2. Raw normalization and the missing test

Linearity in the weighted population gives exactly

    h C_raw = L_c h C_normalized,

because the constant old-population term commutes with itself. Since
L_c=O(log(1/h)), the positive power in SAC still tends to zero after this
multiplication. The same statement for a symmetric pressure term keeps
APT's same-model hypothesis. At each FIXED h the primitive identity can
also be applied to the observation-dependent test difference F_e-F; all
required derivative seminorms tend to zero and the true source mass is
finite. This justifies the stated canonical observation limit. It does
not swap the age and observation limits.

For the LINEAR age population, direct multiplication of the two spatial
columns gives

    C_lin,2 = 2(rho j_n-n j)
            = 2 rho (j_n-a j).

The entropy current is therefore the pairing against

    (partial_x log(1+a))/(2rho),

as LCG4 states. A distributional bound on fixed physical C1 tests does not
bound this posterior-dependent multiplier. The distinction from both the
raw nonlinear population commutator and the scalar entropy current is
correct. The full-threshold identity can also be read directly as the
constant physical-velocity test in SAC's primitive identity; no compact
threshold cutoff is silently treated as the full threshold.

## ALC3. Hinge levels, actual source traces, and the logarithmic range

For a>=0, integrating (a-z)_+/(1+z) from zero to infinity gives
(1+a)log(1+a)-a, while integrating 1_(a>z)/(1+z) gives log(1+a).
Linearity then proves the Bregman representation, with nonnegative
hinge Bregman terms. The arbitrary derivative choice at z=a affects a
null set of levels only.

The level current includes partial_x 1_(a>z). It is a coarea distribution,
not a bounded indicator test. Applying reverse Tanaka, or smooth convex
approximation, to the same actual reverse history gives the source term

    c[1_(g>z)-1_(a>z)]-D_phi_z(a||g)

and subtracts the positive non-source reverse remainder. Both genuine
one-sided entropy endpoint faces stay in the distributional derivative.
There is no replacement of the receiving temporal trace g by a Palm
posterior or by an ordinary-time representative. The finite fixed-h
positive pieces justify integrating the identities in z before taking
any later limit.

The stated tail estimate follows from the two actual source bounds

    total source mass <=lambda |J|,     E sum_source g <=C c.

Thus s_h(z)<=min(lambda |J|,Cc/z), whose integral against dz/(1+z)
has logarithmic size. An additive bound separately at each intermediate
level cannot remove that logarithm. LCG11 retains exactly the receiving
and reverse terms whose cancellation remains unpaid.

## ALC4. Reconstruction of the smooth base calibration

The periodic bump b_c has integral one, second moment
c integral b^2, and nonzero Fourier frequencies on the unit torus.
After composition with the integer k=c^2, each cell of length 1/k
still has the same mass. Taking P_c'=1-b_c and

    j_c=epsilon(c theta+theta')P_c(kx)/k

gives, by direct differentiation,

    partial_t a_c+partial_x j_c=c(1-a_c).

The initial mean is exactly 1-exp(-ct); the smooth switch preserves the
initial zero face. On its support, the mean is uniformly positive for
large c, so choosing epsilon small gives a positive posterior.
The displayed second moment follows by expanding the mean-zero bump.
Its variance coefficient can be chosen below the ordinary Poisson
second-moment coefficient; before the switch that variance is zero.

On the retained strip theta=1, the flux is O(epsilon/c), and its h-weighted
linear commutator is O(c^-2) even in total variation. Integration by parts
gives the entropy current with the sign displayed in LCG14:

    h C^psi = epsilon integral (b_c(kx)-1)log(1+a_c) dx.

Rescaling the bump gives integral b_c log(1+a_c)=log c+O(1).
The complementary integral of log(1+a_c) is bounded, because its
large values occupy only O(1/c) of the torus. Hence the positive
epsilon log c asymptotic is correct, uniformly on the fixed strip.

Only Fourier frequencies that are nonzero multiples of k survive.
Their coefficients are uniformly bounded, so periodic Gaussian
observation gives exp[-C(ke)^2] decay for ke>=1. Since e>=h implies
ke>=c, the stated coarse entropy bound follows from a Taylor estimate
around a density close to one, retaining the exponentially small mean
defect exp(-ct). Coupling within each cell of width 1/k proves the
stated W2 bound. For fixed c the observation limit e->0 still recovers
the fine logarithmic current. This is precisely the noninterchangeable
limit order that the example tests.

## ALC5. The corrected fixed-stream aside and the scope of the verdict

For the companion's streams

    nu_+=(a_c+j_c)/2,       nu_-=(a_c-j_c)/2,

the sum of the two free-transport source variations is at least
||partial_x a_c+partial_t j_c||_1. On the retained strip,
partial_t j_c=0 and

    ||partial_x a_c||_1
       =epsilon k ||b_c'||_1
       =epsilon c^3 ||b'||_1.

The positivity of these two densities holds for sufficiently large c,
because a_c has a positive lower bound there and j_c=O(1/c).
The old streams at +/-1 already fail the target's stable floor and the
whole-graph premise. The large displayed phase source makes this
specific artificial realization unsuitable for FPE's actual source
budget. No bound for arbitrary changing stream speeds is used.

The base calibration is consequently a valid obstruction to an
inference using only the listed base equations, ordinary moments,
coarse entropy, and a small physical commutator. It is not a counterexample
to SAC, to FPE, to a full-row same-field theorem, or to the research target.
The remaining mathematical obligation is a bound on the genuine
posterior-gradient/level-set pairing, or the exact receiving-minus-reverse
source integral LCG11, using actual phase and source chronology.

