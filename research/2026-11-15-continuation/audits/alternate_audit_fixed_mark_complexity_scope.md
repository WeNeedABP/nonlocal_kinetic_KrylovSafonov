# Scope check of the fixed mark complexity calibration

Date: 2026-11-15 UTC. Reviewer: `/root/independent_route`.
Candidate: `../notes/fixed_mark_complexity_closes_the_resolved_probe_class.md`,
HSC v1, Git blob `f9d1128cefc01e62310b96fdcc305c5f79dcceca`.

**Verdict: CHECKED / NO_GAP_FOUND in the stated recovered-theorem,
factorization, and numerical-reporting scopes.** This is not a fresh
audit of all historical HHC dependencies or a continuum certification
of the finite solver.

The reviewer read HHC in full at blob
`91d0e17d7e2a61655f7f81243d59059d028f830a` and its complete-closure audit
`d90945d607b1d944bc9883cee3c8f211d4e1cc13`. HHC includes arbitrary strongly
measurable physical-time dependence of the increment factor c(t,w),
and its conclusion is the complete original bounded-classical interior
Holder target with the Hilbert factor product as an extra parameter.
Its conclusion is not merely phase occupation absolute continuity.

For a measurable nonnegative partition of unity in marks, the displayed
finite-dimensional factorization is exact. The mark vector has Euclidean
norm at most its l1 norm, namely one, while the state vector has norm at
most Lambda sqrt(B). Evenness, stable bounds and the full mark domain
are retained. Positive averaging of the state coefficients preserves
the coefficient box; positive mark partitions preserve the same bound.
Reindexing B time-dependent active templates is legal whenever these
templates/factors are jointly measurable, as in the displayed model.
There is no bound on the number of switches, frequencies, radii, or
phase derivatives in this argument. Thus arbitrary sequential complexity
with a uniformly bounded simultaneous factor norm is already covered.
Growing displayed B does not by itself prove that the optimal factor
norm grows; HSC correctly retains this distinction.

The revised code uses the normalized Cauchy density 1/(pi |w|^2), so
converting to the target convention multiplies both ellipticity bounds
and the factor product by 1/pi. Its mark partition is read from the
wrapped physical mark on the velocity torus and extended periodically
to all physical increments. A finite number of such even templates is
an HHC factorization as well. The seventh grid band contains the
antipodal wrapped mark at radius four; assigning its continuum boundary
values does not affect the integral and does not increase the asserted
upper factor bound. No lower bound on the number of effective continuum
bands is needed by HSC.

I read the metadata, complete final metrics, first/last optimization
records, and hash fields of all four cited JSON reports; I also inspected
the relevant mesh, interpolation, mark, transport, objective, and control
loading code. The three discrimination/TV pairs are respectively

    0.5856130353233107, 0.4586588651706261;
    0.5845466355041177, 0.4576324103544741;
    0.5817851212726921, 0.456217219695421.

They round to the displayed table. The first record has 41 history
entries, iterations zero through forty; its initial values are
0.004562209331347252 and 0.044377357239065905. Each refinement report
has only iteration zero, consistent with fixed-control evaluation.
The saved full q array has shape (8,7,32,32). Its raw-byte SHA256 is
`2beb7d9faa8b07e8c1dc7818e7407077862bdc515fa5577f318e27c70023be29`,
matching every report. The current complete code SHA256 is
`978ea3879449c83a8195d34b435044a6849f08a39426394f4b94c33ba6917760`,
also matching. Reported mass errors are below 2.1e-14 and final minima
are positive. The saved gradient check at step 1e-4 has absolute error
2.039375612827854e-13, below HSC's quoted 3e-13.

These are reporting and finite-model consistency checks. No optimization
was rerun here, and none of these decimals is a verified continuum
separation lower bound. HSC explicitly preserves that limitation and
the fixed-tuple/all-positive-exponents target quantifier. The recovered
HHC theorem therefore closes the proposed fixed-template counterexample
class without asserting a numerical convergence theorem or a resolution
of the unrestricted research target.

Provenance: the reviewer independently noticed and messaged the
time-dependent-template consequence before HSC was frozen, and had
discussed HHC's scope with the parent. This is a separate derivation and
file/data check, not a claim of an uninvolved historical-theorem review.
