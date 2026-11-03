# Independent audit: fixed-dimension source-tail necessity

Date: 2026-11-03. Auditor: `/root/alternative_mechanism`.
Verdict: **NO_GAP_FOUND** in the exact auxiliary scope stated below.
This receipt does not assert a favorable absolute information-current
sign or resolve the unrestricted Holder target.

## Exact material audited

- DNT, `root_all_dimensional_source_tail_necessity.md`, blob
  `b03474f06ad209e237b2ab54cdbfab64bd58df4a`, read in full and its
  local blob hash independently reproduced.
- NST, `alternative_noneven_source_tail_current_criterion.md`, blob
  `a4c3740a7ce686928b5b23b52fee44c7bbeec7ea`, reread in full for the
  source convention, both refits, and all four current faces.
- STT and CST are the exact predecessors identified in DNT1. Their
  previously reconstructed identities are used only in their stated
  conservative, genuine-source, fixed-positive-copy scope.

The audited conclusion fixes EACH dimension d and EACH genuine fixed
source probability law Gamma with density at most
C_Gamma |w|^(-d-sigma). The criterion

    r Gamma{|W|>r} -> 0

is necessary as well as sufficient for universal fixed-positive-copy
linear-age current transfer. The necessity calibration uses that
particular Gamma in that particular dimension. It is not a reduction
to a scalar source and does not replace Gamma's direction distribution.

## Reconstruction of the new multidimensional step

I independently checked the Gaussian-mixture constants. With
g_a^(n)=E[(4 pi S_a)^(-n/2)exp(-|x|^2/(4S_a))], one has

    partial_i g_a^(n)=-2 pi x_i g_a^(n+2)(|x|),
    partial_ij g_a^(n)=-2 pi delta_ij g_a^(n+2)(|x|)
                        +4 pi^2 x_i x_j g_a^(n+4)(|x|).

All inverse moments of the positive stable subordinator exist. These
identities and the whole-space stable density bound give the asserted
relative first- and second-derivative bounds, with the same positive
compact range of a. Convolution with a weakly continuous family of
probabilities supported in a fixed compact ball preserves the needed
uniform bounds and continuity.

For the two translates p_0=h(.+c)/2 and p_1=h(.-c)/2, the ratio b=p_1/p
is nonconstant: a constant ratio would make the positive integrable h
periodic in the nonzero direction 2c. Integrating the relative score
bound over this fixed segment gives b(x)->1/2 uniformly at infinity.
This limit is the decisive additional multidimensional fact.

If a vector u were in the null space of
F=int p grad b tensor grad b, positivity and continuity give
u.grad b=0 everywhere. Thus b is constant along every line parallel
to u. The limit at infinity then forces b identically 1/2, a
contradiction. This verifies strict positivity also in directions
perpendicular to c; axial symmetry does not create a null direction.

Taylor expansion gives D(z)=z.F.z+O(|z|^3). For any nonzero z,
D(z)=0 would imply the forbidden periodicity b(.+z)=b. At large |z|,
discarding the uniformly integrable p-tail first proves convergence
to int p(b-1/2)^2>0 uniformly in direction. Compactness of the density
parameter family gives uniform minima in all three regimes. Therefore

    D(z)=int p(x)[b(x+z)-b(x)]^2 dx ~ min(|z|^2,1)

is justified for every vector z, uniformly on the fixed rectangle.

## Genuine source and remainder checks

The actual constant isotropic stable row can contain lambda0 Gamma.
Its amplitude must be chosen at least lambda0 C_Gamma (or one can use
an already sufficient upper-row amplitude). Removing a non-even
finite channel retains the appropriate canonical compensation drift
in the residual. Adding one true channel mark therefore shifts the
actual terminal position by uW, so the Mecke/Palm identity
P_i/lambda0=p_i*J_(eta,t) is exact, with the unchanged even TOTAL row.

For |z|<=1, compensated Taylor expansion is paid by |z|^2 p_i(x),
uniformly for bounded shifts. For |z|>1 the split into
|z|>=|x|/2 or |x-z|>=|x|/2 gives the stated d-dimensional tail
convolution bound. This proves BOTH the relative O(u^sigma) bound
and the L1 bound by E min(u^2|W|^2,1). Exponential age averaging gives
relative O(eta^sigma) and L1 O(A_eta) remainders.

The common truncated vector mean tends uniformly to zero. Consequently
the new and old masses are uniformly comparable for small eta, and
the exact posterior numerator in DNT5 yields BOTH refits bounded by
C[|m_(eta,t)|^2+eta^sigma A_eta]. No first-order mean term has been
silently discarded. The vector Cauchy--Schwarz estimate

    sup_t |m_(eta,t)|^2
       <=2 eta^2 L^2+2 Gamma{|W|>L} A_eta

is valid also for non-even Gamma. Along a tail-failure sequence
A_eta>=c eta it makes this contribution o(A_eta), by taking eta->0
before L->infinity.

The debit D_J is comparable to A_eta on each positive physical-time
substrip. The omitted exponential-age tail is exponentially small;
a fixed genuine probability source has A_eta>=c_Gamma eta^2, so this
error is negligible. The exact perspective expansion has the correct
new-density refit. Inserting it into the CST four-face ledger leaves
faces O(lambda0 A_eta), reaction of order lambda0 A_eta/eta, and two
lower-order refits. This gives DNT14 on the stated failure sequence.
When Gamma is even the vector mean vanishes identically, justifying
the stronger all-small-eta statement. The non-even subsequence
qualification is necessary and has been retained.

Finally, replacing both anchor atoms by fixed smooth compact phase
densities only inserts Law(X_*+tV_*) into the common density family.
It preserves the actual Palm identity and all uniform compact-family
arguments. There is no hidden initial-Dirac limit in this extension.

## Primary source checked independently

Opened the publisher's complete PDF of K. Bogdan and T. Grzywny,
*Heat kernel of fractional Laplacian in cones*, Colloquium
Mathematicum 118(2) (2010), 365--377, DOI 10.4064/cm118-2-1:

https://www.impan.pl/shop/en/publication/transaction/download/product/88050

Equations (2)--(5), printed pages 367--368, give Fourier normalization
exp(-t|xi|^alpha), stable scaling, and the whole-space two-sided bound
t^(-d/alpha) wedge t|x|^(-d-alpha). These are precisely the imported
facts. The derivative identities and Fisher argument above were
reconstructed directly; no killed-cone estimate is used.

## Scope retained

This is a sharp criterion for a fixed-source auxiliary transfer on
a positive copy rectangle. It neither makes the original information
current nonpositive nor supplies a zero-copy uniform bound. The
calibration is an actual admissible constant-row stochastic law, but
it is not a bounded-classical-solution Holder counterexample.
