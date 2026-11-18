# Independent audit of complete matching and its logarithmic waiting ledger

Date: 2026-11-18 UTC. Reviewer: `/root/alternative`.
Candidate: CLR31 v2,
`../notes/communication_complete_match_logarithmic_ledger_v2.md`,
Git blob **`8ddf0b41071b4d007790f510596351a71de656d1`**.

**Verdict: NO_GAP_FOUND in the actual sharp-profile integrability,
conditional logarithmic closure, and explicitly scoped envelope
obstruction.** The signed numerical closure condition is not established.

The complete v1 source and every v2 change were read. GLR31, GTM31 and
FTL31 were previously independently audited at their stated frozen
versions. The complete inherited MRP and STE sources were read again:
`24bf43568433987c8b6f000bae1ca60d227d8b25` and
`a1de247bcedcfc1a67087f94cacc7252ab3a76b2`.

## Actual global laws and unbounded optional limits

The prescribed MRP initial law can be concentrated at the two exact
sharp anchors with a retained binary tag. Conditional margins have their
exact initial values and the same structural stable bounds. At fixed
sharp exponent, diagonal compactness on finite intervals constructs
one global law with the exact profile martingale on each finite interval.
The retained relaxed controls, fixed-time maximal moments and profile
uniform integrability are the same quantities already proved in MRP;
no consistency or uniqueness of its initial finite-horizon choices is
needed.

At an accepted stage, the receiving position is still controlled by
the actual quiet prehistory, and the full receiving velocity has the
heavy-tail variable `U`. The STE symmetric gauge therefore gives (6).
Its `alpha` moment is integrable because `alpha<sigma`; summing over
the decaying actual survivor masses proves (7).

For unmatched fallbacks, the normalized phase moment controls
`|W|^alpha` and `|Y|^(alpha/(1+sigma))` whenever `alpha<r`.
Unnormalized Holder gives exactly the combination in (8). Both the
survivor mass and its unnormalized moment decay with the same geometric
factor, so the fallback contribution tends to zero if
`alpha/sigma<beta`. Bounded-horizon optional sampling followed by these
two estimates preserves the exact two initial means. Thus the infinite
sharp-profile identity does not rely only on almost-sure finite stopping.

## Exact common-characteristic gauge and geometric waiting cost

Identical receiving velocities and identical intercepts cancel the
entire symmetric spatial gauge term. The gauge is exactly
`Delta^(1/sigma)`, so (10) follows from the original STE constant
`1+C_s alpha`, bounded by `exp(C_s alpha)`.

Constant thinning preserves the common full-tail distribution at every
stage. Its normalized `U` law is independent of the stage index in the
accepted output distribution. Hence the displayed envelope has expected
logarithm

\[
\log t_0-g_{\sigma,z}+(\log2)\sum_{j\ge1}\delta_j.
\]

The stage index has a structural exponential tail, and `log U` also has
an exponential tail. This proves a uniform second-order expansion at zero
of the envelope's moment-generating function. The uniform strictly
negative condition (15) is consequently a valid conditional sharp-profile
contradiction, with the original `1+O(alpha)` coefficient retained.

Summing both unnormalized mass/moment recurrences gives (17). The
opposite inequality `m_j<=p delta_j` yields
`delta_j>=(1-p)^j` and the lower waiting bound (18). Jensen then obstructs
this particular envelope certificate when its mean logarithm has the
wrong sign. It is not a lower bound on the actual lag.

## Variable deterministic stages and the clarified moment premise

The full-tail mass in (21) follows by scaling FTL's actual compact
position radius, velocity radius and quiet threshold. The survival
function (22) is the exact integral of the normalized receiving density.
The conditional logarithmic excess in (24) is decreasing in `L` and
equals `1/sigma+1/(sigma+1)` at one. Thresholding the largest receiving
variables maximizes its logarithmic integral at a fixed retained mass.

Version 2 explicitly assumes a positive moment of the deterministic
right endpoint of the accepted stage, and offer bounds uniformly below
one. These premises justify every term in the telescoping identity (25):

- the positive logarithms and `delta_N log t_N` boundary are paid by
  the right-endpoint moment;
- on `k<=1`, the bound `p_0<=C lambda k^(1+sigma)` and
  `k^sigma log(1/k)<=C_sigma` pay the negative duration logarithm;
- uniform subunit offers give `delta_j<=delta_(j+1)/(1-P_*)`, so the
  needed sum of `delta_j k_j` is controlled by the logarithmic age budget;
- `S_sigma(L) log L` is bounded, which pays receiving-cutoff logarithms
  on both the small- and large-stage-ratio portions.

No difference of divergent positive and negative series is required.
For this full-tail construction, RTI31 also supplies a direct sufficient
way to obtain the endpoint-moment premise from an actual receipt-time
moment; that extra refinement is not needed as an assumption here.

From `m_j<=p_j delta_j`, the relation
`delta_(j+1)>=m_j(1-p_j)/p_j` is exact. It gives the numerical obstruction
(26). The two bounds in (27) use respectively the original compact
position radius and the quiet-event velocity threshold, with
`chi(1-chi)<=1/4`. The two regimes `k<=1` and `k>=1` produce the lower
functions `a_*(L/k)^sigma-log(L/k)` and `b_*L^sigma-log L`.
Their stated derivative conditions make them increasing on their
respective domains. This establishes (28)--(29), within the declared
class of deterministic stage schedules and explicit minorants.

## Scope after the receipt-interval refinement

CLR31 v2 expressly retains the older velocity-only envelope (4).
RTI31, blob `22aada2c303a7074e1aeb9b0e5f94672b5f83172`, uses the
intercept coordinate as well and improves its logarithmic gain. The
candidate's version record correctly says that its numerical obstruction
must be revised before applying it to that sharper envelope. Neither
version bounds the best joining of actual receipt-time conditional laws.

Thus the complete actual-law/optional-stopping bridge and logarithmic
ledger are established at the stated scope. The remaining all-order
mathematical obligation is a favorable full balance of the actual lag
gain and waiting cost, or a different native communication mechanism.
