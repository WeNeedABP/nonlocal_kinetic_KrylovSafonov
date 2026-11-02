# Independent audit of the averaged Borel-feedback realization

Date: 2026-11-02. Auditor: /root/signed_current.
Source: `rank_averaged_borel_feedback_realization.md`, frozen
`951384b59db21c6ebfefc22e160cb5e28574bd90`.
Verdict: NO_GAP_FOUND in the stated bounded-jump feedback-realization
scope, with the two harmless explicit-version qualifications below.
The theorem does not supply a phase-Markov or Borel-right family.

## Primary theorem checked

I independently opened Kurtz--Stockbridge's complete primary EJP
paper, *Stationary Solutions and Forward Equations for Controlled
and Singular Martingale Problems*, 6 (2001), paper 17:

https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/download/90/90-179-1-PB.pdf

Condition 1.2 on printed page 5 requires continuity of the CONTROLLED
generator, a growth envelope, a separable graph core, fixed-action
pre-generators, and a point-separating product algebra. Corollary 1.12
on pages 9--11 gives a martingale realization of the selected Borel
feedback forward equation with every prescribed marginal. Its
conclusion does not assert the Markov property. Remark 3.5 on page 22
explicitly distinguishes cadlag paths in the compact embedding from
physical cadlag paths. These are exactly the theorem and qualification
used in ABR, not a stronger Markov-selection statement.

## Controlled generator and barycenter

The measure (1 wedge w^2)1_(|w|<M)nu(dw) is finite. Its L1 space is
separable, so the bounded closed weak-star set of even rows is compact
metrizable. Lower and upper bounds and evenness survive barycenters.
The original predictable row gives a measurable control after the
usual dt dP identification.

For each compactly supported smooth f, the compensated difference
divided by 1 wedge w^2 varies continuously in L1 of that finite
measure, locally uniformly in phase. Taylor's formula supplies the
small-mark domination. Outside a fixed phase compact set the jump
term vanishes because the marks are bounded; the transport term is
also bounded and compactly supported. Joint continuity and boundedness
of A^k f therefore hold. The all-mark linear subtraction is legal as
one compensated difference even when integral |w|nu(dw) diverges.

Uniform C2 approximation on growing supports gives the required
countable graph core. Constants, products and separation are correct.
Fixed k is realized by the centered kinetic Levy law; B=0 has the
constant-process pre-generator. In the time extension one includes
the compactly supported C1 time factors used in the corollary's proof.

Disintegration on time, phase and the compact row space is legitimate.
The Borel barycenter can be represented jointly in (t,z,w), then
symmetrized and clipped on a null set without altering the martingale
problem. The new marginal flow is precisely the flow against which
that null set is null. The forward equation follows by expectation
of the original martingales. With psi=1, the corollary's local
integrability hypothesis is automatic.

## Physical paths and nonexplosion

The proposed W=1+sqrt(1+x^2)+v^6 is smooth, proper and initially
integrable. The transport contribution is at most |v|. In the jump
expansion, odd powers of w cancel by evenness and the remaining terms
are bounded by C(1+|v|^4). Hence A^k W<=C W uniformly in k.

For smooth increasing concave chi_R, the exact chain remainder is
nonpositive. Also s chi_R'(s)<=chi_R(s) when chi_R(0)=0. Thus
A^k chi_R(W)<=C chi_R(W). Each chi_R(W) is constant plus a smooth
compactly supported function. Choose the embedding core to include
these functions for integer R, or use its uniform approximation
property to extend them continuously to the compact embedding. This
makes the displayed supermartingale and maximal-inequality argument
legal before physical path regularity has been established.

An escaping physical sequence takes chi_R(W) to its plateau, so a
compactified path reaching the exterior of {W<R} must reach a level
at least R of this continuous test. The nonnegative-supermartingale
maximal inequality bounds that event by C_T E W_0/R. After R tends
to infinity, paths remain in a physical compact set on each finite
horizon almost surely. The inverse embedding is continuous on that
set, which supplies the physical cadlag version and excludes hidden
escape/reentry at infinity.

Localized coordinate and exponential tests then identify the kinetic
semimartingale characteristics. The x-coordinate has only its drift
v. The velocity symbol has the displayed jump measure and zero
Gaussian part and drift. Bounded quadratic jump rate and the sixth
jump moment give the H6 maximal estimate and true-martingale property.
No uniqueness or Markov selection is used in these steps.

## Actual annular marking

On a fixed nonzero annulus the original jump count is locally finite.
Give each such jump an independent uniform mark, REVEALED AT THAT
JUMP. Conditional retention probability lambda0/bar k produces the
constant even marked intensity lambda0 1_A nu(dw)dt. This is the
intended enlargement of the past filtration; revealing all retention
coins in advance would not give the same compensator calculation.

The finite-rate exponential martingale for deterministic mark tests
then gives the conditional Poisson Laplace functional on future
deterministic intervals. Hence this is a genuine constant annular
channel relative to the enlarged past. Its future is still the actual
future of the new feedback law. Subtracting the channel preserves
evenness of the residual row but does not make that residual path
independent of the source.

## Scope conclusion

The exact ordinary graph and every deterministic marginal transfer
to the new law. The old hidden source histories do not; new cohorts
must be built from the new actual marked channel, as ABR states.

The distinction between Borel feedback and a Markov/right-process
realization is substantive. The primary corollary supplies the former.
Neither its Markov-chain approximations nor the physical cadlag repair
supplies conditional independence of future and past given phase.
MAC/MAF's additional premise consequently remains open for this law.
