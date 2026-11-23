# Independent audit of BRC36

21 November 2026 UTC. Auditor: `/root/contact_current`.
**Verdict: NO_GAP_FOUND at the stated fixed-tube, actual-law scope.**

Candidate: `../notes/particle_bounded_recent_ridge_clock_and_potential.md`,
exact Git blob `616ab8553e696b62425563e66f8bc9717fc017f1`.
The candidate credits `/root` with the explicit corrector and
`/root/height_particles` with its reconstruction. I did not develop
that corrector. I authored the antecedent RDC36 endpoint estimate;
that is provenance, not independence for the kernel result itself.
This review independently checks BRC's new physical occupation and
potential calculation.

I read the complete candidate, DCP36
`0aaec6250a661941ad25659646083c50f81902da`, the complete TPD26 source
`6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`, and its complete matching
audit `721f8252bd7cdc40aab6b7a7a0fb32ac1fce6b46`. The two TPD files
were fetched at the frozen historical base when they were absent from
the selective local materialization. The proof uses TPD's actual
predictable-row theorem, not a reference-copy density.

## 1. Normalization and scalar transport

With h=T-t and dt=h d tau, differentiating D h^(-alpha) gives
alpha X+V, because alpha=1+beta and D'=W. Differentiating W h^(-beta)
gives beta V plus the scaled jumps. A jump w=h^beta zeta changes the
stable compensator by the factor h h^(-beta sigma)=1. Its coefficient
is the actual k_t(h^beta zeta), preserving evenness and both bounds.
No symmetric-truncation drift is generated.

For psi=phi(x)chi(v), chi(v)=v/sqrt(r0^2+v^2), I reconstructed B7.
On supp phi', |x|<=2L. If |v|>=r0>=8alpha L, then

    (alpha x+v)chi(v)
      >=(|v|-2alpha L)|chi(v)|>=c|v|.

For |v|<r0 the v chi(v) term is nonnegative, and the remaining
negative term is bounded by C_L times the indicator of this bounded
velocity range. That indicator is bounded by a constant times
<v/r0>^(-sigma). Also

    v chi'(v)=(v/r0)/(1+(v/r0)^2)^(3/2),

which is bounded and decays quadratically. Its absolute value is
bounded by C<v/r0>^(-sigma) because sigma<2. The fact that phi may be
chosen nonnegative does not give a sign to v chi'; its negative part
is correctly retained in the soft error.

## 2. Full stable marks and all-dimensional projection

For |v|<=2r0, scaling reduces the paired stable integral of chi to the
fixed smooth bounded profile. For |v|>2r0, the second derivative of
chi on the entire segment [v-w,v+w], |w|<=|v|/2, is at most
C r0^2 |v|^(-4). Integrating the paired Taylor bound gives

    C r0^2 |v|^(-4)|v|^(2-sigma)
       =C r0^2 |v|^(-2-sigma)<=C|v|^(-sigma).

All larger marks cost the bounded range of chi times their full tail
mass C|v|^(-sigma). This is precisely the far form of B9. No first
moment or discarded receiving tail is used.

The projected one-dimensional row is obtained by integrating the
original d-dimensional mark density over w_perp. Substitution
w_perp=|w_j|z gives the stable power |w_j|^(-1-sigma), with fixed
positive lower and upper coefficients. The map
(w_j,w_perp)->(-w_j,-w_perp) proves evenness even when k is not
separately even in each coordinate. Thus each coordinate estimate is
legitimate for the full original row.

If |V|>=sqrt(d)r0, its largest absolute coordinate is at least r0 and
at least |V|/sqrt(d). If also |X|<=L, all relevant position coordinates
lie in the interval where phi'>=1. Summing B10 therefore gives B12
with the displayed structural dimensional factor. There is no hidden
angular derivative depending on remote X.

## 3. Conditional soft error and honest stops

TPD allows a positive projected ball exponent b0<sigma at every honest
starting stop. A dyadic annulus sum then gives the conditional soft
bound for exponent sigma itself; it does not require an ambient
velocity density. The deterministic time substitution u=(t-S)/(T-S)
produces exactly the integral in B13.

Writing A=r0^sigma, its two parts are bounded by

    log(1+A),
    C A^(b0/sigma) int_0^(1/(1+A))
                         s^(b0/sigma-1)ds<=C.

Thus C_(r0)<=C[1+log(1+r0)] is valid. T and the remaining duration are
known at S; no later stopping endpoint or anticipating velocity centre
is used. The proof is conditional on the actual augmented history.

Dynkin's formula has the correct sign: G Psi>=c a-error implies

    c E int a <= E Psi_exit-Psi_start+E int error
                    <=2||Psi||+E int error.

The bounded corrector therefore pays both endpoints, including an
actual overshoot at a physical exit. Velocity/phase localization is
appropriate when sigma<=1; it avoids a first velocity moment in the
transport formula. The error has a conditional integrable majorant,
and the target clock is nonnegative. Fatou removes the physical
localization and monotone convergence removes the age floor. This
checks B14--B15 without assigning any limit to the corrector at T.

## 4. The new height is an actual potential

The total nonnegative clock has finite conditional expectation from
every start, and in particular finite expectation from the entrance.
Its usual conditional future potential has a cadlag class-D version.
The accumulated cost is a preterminal time integral, so no terminal
cost atom appears. Consequently P_ridge,T=0 and

    dP_ridge=dM-a_t dt

are valid. The bounded conditional estimate extends to the optional
version at all honest stops. This is one fixed-terminal potential and
creates no reset face.

For constant theta>0, U=S+(gamma/theta)P_ridge has exactly the source
and exponential factorization in B19. All physical receiving values
of the potential remain part of U_post. The source is a positive
gamma a_t times the SAME sending weighted test, while the coarse
factor lies between exp(-gamma K_ridge) and one. No physical row has
been tilted or thinned. U>=S preserves the native lower comparisons
at precisely their original legal trace scope.

## 5. Scope retained

The conclusion pays the declared compact normalized-position ridge.
The constant may depend on L and the consequent velocity threshold
r0. Summing over unbounded L requires a new argument; BRC does not
supply it. A generic pointwise copy bound by log information, an
intermediate-position ridge bound, and the capped far tail are not
consequences of this audit.

Likewise a law known only before a true legal exit is not silently
continued. The stopped corrector estimate keeps its bounded exit
face, and a future potential beyond that exit requires the same
full-law extension premise as DCP/PMR. The target regularity problem
remains unresolved after this auxiliary clock theorem.

No candidate changes are requested.
