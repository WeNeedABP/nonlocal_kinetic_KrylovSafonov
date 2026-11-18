# Independent review of the independent-age receiving comparison

Reviewed 18 November 2026. MTA29 v1, Git blob
**93eca0fbf0f4985e205b93d55718e5b832ca7595**. Equations (1)–(3),
the integrating-factor orientation, and the mixed-face counting pass
review. The final \(q=1\) product sentence needs the original prior
factor written once, as specified below.
[Source version](../notes/native_independent_ages_and_true_faces.md)

## Directional source calculation

At a fixed time vector \(\mathbf s\), conditional independence given
one immutable bit gives the exact products of good and failed
subdensities in (1), with a single prior \(\pi_i\). The observable is
defined by the true status of each slot at its own deterministic
cutoff. There is no common chronological stopping time at this vector.
Fix every coordinate except \(d\) and divide the other status patterns
into the group with at most \(q-2\) failures and the group with exactly
\(q-1\). In the former group both choices of status at \(d\) survive,
giving the complete density \(g_i^d+b_i^d=p_i^d\). In the latter group
only the good status survives. This proves
\(P_i=\pi_i(U_i p_i^d+D_i g_i^d)\), including \(q=1\) with \(U_i=0\).

As \(s_d\) increases at fixed \(T_d\), the first term uses the
unrestricted one-coordinate forward law. The second has that same
forward row and the true terminal sink of slot \(d\). Its coefficient
\(\pi_iD_i(\mathbf y_{-d})\) is frozen throughout this directional
derivative. This gives (2). In particular a failure of slot \(d\)
when a tuple may still survive creates no artificial total removal.
The marked numerator on the resulting color submeasure is a positive
sum of the actual sources and retains the ellipticity and evenness
bounds. For an exogenous fixed KBG mask the identical calculation
uses the recorded ordinary background phase at the target failure
time whenever slot \(d\) is hidden.

## One-factor singularity and the sweep

PBS on this single physical block and its positive-floor Mellin
transform gives (3), with \(\gamma\) structural times
\(R^2\theta(1-\theta)/\ell\) and a debit from both true color
removals. A positive fixed whole-tuple KBG background is one way
to bound the untruncated Euler gradients. Gradient and finite secant
requirements still apply for any other population. Because only one
slot evolves, the coefficient in this direction has no factor \(k\).
On \(h_d=T_d-s_d\),
\(d_{s_d}h_d^{-\gamma}=\gamma h_d^{-\gamma-1}ds_d\). Multiplying by
\(\prod_j h_j^{-\gamma}\) cancels the homogeneous adverse term and
leaves the true directional debit multiplied by this entire product.
Integrating in an independent \(T_d\) gives a locally integrable
factor at a fixed receipt time precisely for \(\gamma<1\).
Tonelli gives the same scalar product gate under genuinely independent
Lebesgue horizon integrations. An Euler debit may itself depend on
the horizons, so the scalar gate is only an integrability statement
about this displayed weight.

In the ordered sweep, slots \(1,\ldots,d-1\) already on the common
fine end contribute exactly \(h_0^{-\gamma(d-1)}\). For the claimed
absence of early receipts, the untouched slots must be good almost
surely at the frozen starting cutoffs. A selection at physical time
zero suffices when the untouched cutoffs are time zero. A selection
made at any other starting time must retain its own initial mass,
conditional path data, and future validity. Under this premise, at
most \(d-1\) previous slots can have failed, so the \(D_i\) term
vanishes before \(d=q\). For a pair of contributing statuses at most
\(q-1\) previously advanced slots can be failed on each side. Removing
the union of the two failed sets leaves at least
\(\max(0,d-1-2(q-1))\) previously advanced good-on-both slots.
Further masks have to be removed before using a TKH good-support
estimate. These counts alone give no positive fine guard in the first
\(2q-1\) directions.

## Shared-prior endpoint factor

For \(q=1\) with no masks the exact formula from (1) is
\[
 F=\pi_0^{1-\theta}\pi_1^\theta
        \prod_{j=1}^k\int (g_0^j)^{1-\theta}(g_1^j)^\theta .
\]
The note calls \(F\) the product of the one-slot affinities in the
final paragraph. Its definitions leave the displayed prior multiplier
outside that product. Paying this single constant preserves the
claimed cancellation against a comparison with the same original
prior. It never becomes a \(k\)-fold prior factor. This normalization
qualification leaves (1)–(3) and the unprotected mixed faces intact.

Inputs checked include PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c
(review ca80879166b6ef1474bf3a34ba39da3a66b0ab80), TKH29 v1
de834fc8372a05a0fb96099c6ce5b2cd486bbc49 (review
17c1cad65a5eb7cd28a866d6f7479631c8197f5c), OTR29 v1
28004b5d430372115f827be856dee0fe159d54aa and KBG29 v1
336340df57112d9f8a325ad88fac9104fffc021a (review
1de854572d43794f5590fcf674fc69906d85dda1). A paid mixed-face estimate
and the unrestricted classical Hölder target remain open.
