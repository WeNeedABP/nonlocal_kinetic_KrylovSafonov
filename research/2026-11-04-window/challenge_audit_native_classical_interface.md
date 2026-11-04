# Independent reconstruction of the native classical failure interface

Date: 2026-11-04. Auditor: `/root/core_challenge`.

CANDIDATE_VERSION: `root_native_classical_failure_interface.md`, Git blob
`c45d18bd327ed2d39805ddb4a85b829cb6dd9aa8`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent written reconstruction.
The complete initial NCI source was read, together with STF1--6, NLB2--4,
DSC1--3, and the previously read ZEP/SCG/AHB inputs. The classical-extension
wording was corrected during this audit; the frozen version above was then
checked at that change. This is not a formal proof certificate.

SCOPE_CHECKED_AND_NOT_CHECKED: Native failure normalization, local sharp
seminorm, slow diagonal with a fixed ancient future buffer, spatial-only
extension, all-velocity polynomial envelope, actual post-exit formula with
Borel exterior data, a.e.-source interface, and application of the signed
finite-core gate. No estimate making the signed response vanish is proved
or audited here. No Hölder conclusion for the unrestricted target follows.

VERDICT: NO_GAP_FOUND in NCI1--6 at the stated scope, after the extension
regularity repair recorded below.

## 1. Normalization and the exterior scale

STF3 chooses classical same-time almost-maximizers with

    A_m>=(1-e_m)S_m(rho_m/b_m)^alpha,
    R_m=c b_m/rho_m.

Therefore

    A_m^(-1)<=(1-e_m)^(-1)c^(-alpha)S_m^(-1)R_m^alpha.

For e_m tending to zero and alpha in one fixed small structural interval,
the constants are uniform. The original normalized global velocity-strip
bound is at most C/A_m, including the subtracted anchor. Hence NCI3 is
exactly the original far-scale bound. In particular it supplies neither
nor needs an independent bound C L_n^alpha after L_n is chosen slowly.

The rescaled source is rho_m^sigma/A_m. Since b_m<=1, rho_m<=1 eventually,
and alpha<sigma, this is at most C/S_m and tends to zero. The exact
Galilean scaling preserves the physical increment-even stable interval.
Using NLB3 at a fixed order needs none of NLB1's separate near-local
Liouville hypothesis: STF3 already states the fixed-order version.

## 2. The diagonal and local seminorm

The relative boundary-weight estimate in ZEP1.3 is uniform on any fixed
normalized compact. Both pair weights divided by b_m tend to one there,
and the almost-maximizing factor tends to one. Thus the prelimit same-time
seminorm tends to at most one locally, before taking a uniform function
limit. This is genuine information about the native sequence.

For each fixed integer n, STF compactness and this relative-weight bound
hold eventually on `[0,T+b] x {|x|,|v|<=4n}` after time/spatial reflection.
Choose the next native index after the desired approximation, seminorm,
source and R_m-size tolerances all hold. This supplies the stated slow
diagonal with L_n=n, or any slower increasing radii. Its constants may
be chosen on one fixed time strip; the earlier ancient times corresponding
to `[T,T+b]` are available. No future extension across the ancient top cap
is being used.

The spatial cutoff equals one on |x|<=2L_n. It therefore preserves the
native seminorm and all receiving values on the stopped source region
|x|<=L_n. One should read the displayed native bound on |x|<=4L_n as a
bound on W_n^native: after cutoff, it is used only where the cutoff is one.
Every fixed compact eventually lies there, so the claimed growing-compact
information needed by the gate is retained. No claim of a sharp seminorm
across the cutoff transition is needed.

## 3. Polynomial bound at every possible actual exit

STF4 bounds the central value u_m(t,0,0) uniformly on the fixed time strip.
For |x|<=3L_n and |v|<=c_1 R_m, shrink c_1 and choose the slow diagonal so
the two same-time points lie inside the expanding weighted box. STF3.2
then gives

    |W_n(t,x,v)|<=C_(T+b)[1+|v|+|x|^(1/(1+sigma))]^alpha.

For |v|>c_1R_m, the original exterior bound gives

    |W_n(t,x,v)|<=C S_m^(-1)R_m^alpha<=C|v|^alpha,

eventually using S_m>=1. Outside the spatial cutoff support the field is
zero. These two estimates therefore provide one global polynomial
envelope in every phase that can occur as a true stopped endpoint.

If the process exits the L_n cylinder, its phase supremum is at least L_n.
The envelope and the structural maximal beta moment imply

    E[|W_n(S_n,Z_(S_n))|; exit]
       <=C L_n^(alpha-beta) E(1+sup_(t<=T)|Z_t|)^beta.

The same calculation with 2alpha gives the asserted squared UI tail when
2alpha<beta. In particular a huge exit jump is handled by its own actual
size. Multiplying the crude C R_m^alpha/S_m bound by L_n^(-beta) would
have been unjustified; the candidate does not do that.

## 4. Borel exterior values and the exact exit jump

The original target guarantees classical regularity inside the equation
region, but permits bounded Borel exterior velocities. One cannot demand
a C-infinity function that agrees with an arbitrary native classical
field on an open set. The audited version correctly uses an extension
of the same Ito-adequate classical regularity, made by a compact cutoff
inside the larger native classical neighborhood. It makes no convolution
or false C-infinity claim.

Let q_n be the difference between the original global field and this
classical extension. It is zero on the stopped source closure and a full
velocity margin. Hence it is zero along the path before exit and also
at a continuous spatial exit. At a jump exit the only extra value is
the actual Borel q_n(t,Z_(t-)+(0,w)). Such a nonzero difference requires
|w|>=1. It is bounded for each n and is integrated against a finite
jump intensity. The process t -> 1_(t<=zeta_n) is left-continuous and
adapted, hence predictable; it retains the exit jump rather than deleting
it. The compensated jump formula gives exactly the exterior collision
correction. Adding it to classical stopped Ito for the extension gives
the true post-exit formula for W_n with its original exterior values.

Finite-n integrability then follows from bounded local core Hessians and
bounded global values on the finite coarse tail. The constants may depend
on n, which is sufficient for the signed identity; uniform positive core
variation is not being assumed in order to justify that identity.

## 5. The a.e. source is paid by the literal finite-proposal law

At a fixed deterministic t>0, condition on all potential proposal times
before t, the state at the last such time, and the corresponding past
driving history. The last interval has strictly positive length almost
surely. Its remaining baseline increments are fresh independent additive
kinetic stable increments, since the potential clock is independent of
that baseline. The condition of no further potential proposal does not
bias the baseline increments.

The additive kinetic increment has a phase density. For completeness,
its characteristic function has the form

    exp[-c integral_0^a |eta+s xi|^sigma ds],     a>0.

After rescaling, compactness on the unit sphere of (xi,eta) gives a lower
bound by a positive constant times
`a|eta|^sigma+a^(1+sigma)|xi|^sigma` in its exponent. Its characteristic
function is therefore integrable and yields a continuous bounded density.
A mixture over the conditional starting state and positive last age remains
absolutely continuous, even if its density has no stated uniform upper bound.

Consequently the full process has a phase density at every positive fixed
time, and its dt occupation ignores a joint spacetime Lebesgue-null source
exceptional set. Restricting to alive times only reduces that occupation.
This argument depends essentially on the finite-proposal construction; it
does not establish such a result for arbitrary infinite-feedback laws.

## 6. Signed gate and the remaining mathematical debt

The reflected transport has the correct sign:

    W(t,x,v)=u(-t,-x,v)  implies
    (partial_t+v dot grad_x)W+L_(k^reflected)W=-h^reflected.

SCG's extreme-row algebra therefore applies to the original reflected row.
Its initial loss is transferred from the same compact receiving fibres
by local uniform convergence. Its range debit is C alpha before exit
and the polynomial tail above at exit. Its source debit is the actual
rescaled source, with no changed exterior tail because collisions keep
the spatial coordinate fixed where the cutoff is one.

The alive two-jump component is constructed after r is fixed and before
the native diagonal is taken far enough. It stays inside the source
cylinder and supplies the claimed positive common mass. Thus NCI9 is a
valid conditional lower bound for the native signed core response.

MOST_FRAGILE_STEP_RECONSTRUCTED: The polynomial endpoint envelope from
the TWO original scales R_m and L_n, followed by the Borel exterior
exit-jump compensation. Both retain the actual post-jump value.

ISSUES: The original smooth-extension wording was too strong for native
classical inputs; it is repaired in the frozen version. No further gap
was found in the stated auxiliary theorem. The signed-core payment
remains explicitly unresolved, so no whole-target completion is asserted.

SOURCE_AND_HYPOTHESIS_CHECKS: STF's fixed-order classical blowup and temporal
compactness, NLB's exact scaling/far-tail bounds, ZEP's relative weights,
DSC's same compact receiving fibres, AHB's range and actual stable moments,
and SCG's signed identity were matched to their stated scopes. No continuity
of the original kernel, source-receiver symmetry, or new density premise is
added to the target.
