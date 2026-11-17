# Delta audit of compact-core coercivity with only spatial tightness

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.

```text
CANDIDATE_VERSION: CCA27 v2, blob 72570f0f55850db2fee1bbe2fd51047b327d3adb
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker source/delta audit,
 building on the complete CCA27 v1 audit by this reviewer.
SCOPE_CHECKED_AND_NOT_CHECKED: Replacement of compact birth by declared
 normalized-color spatial tightness; covariance retention on one compact
 phase core; actual first-source per-S tightness; unchanged compact-core
 affine lower risk. The OGC current corollary keeps its original separate
 spatial moment hypotheses. No target communication theorem checked.
VERDICT: NO_GAP_FOUND
```

The v1 remains valid within its stated compact-birth scope and is
preserved at blob f88bee9d488a9030eff7947e557bec39240f2a27. Its
complete audit is `audit_pressure_compact_core_affine_risk.md`, blob
e0950d42e0eb4f332821a80fb8e5117334765bca. This review read the whole
v2 delta and all changed source claims, while retaining the byte-checked
unchanged coercivity and positive-kernel argument from v1.

## Compact covariance survives the weaker spatial hypothesis

Let the normalized original colors satisfy E_i|V|^p<=M_p for some
p>2 and P_i(|X|>R)<=omega(R)->0. On the common core
K_R={|V|<=R,|X|<=R}, for j=1,2,

    E_i[|V|^j 1_(K_R^c)]
       <=M_p R^(j-p)+M_p^(j/p)omega(R)^(1-j/p).

The first term is the velocity tail. The second is Holder applied to
the actual joint law on the spatial-tail event; no product independence
or joint high spatial moment has entered. Together with
P_i(K_R^c)<=M_p R^(-p)+omega(R), this gives uniform convergence of
the mass, first velocity moment and second velocity moment on the core.
After normalizing its mass, which is at least 1/2 for large fixed R,
the conditional covariance differs from the unconditional covariance
by at most C[R^(2-p)+omega(R)^(1-2/p)].

MAL at ONE fixed observation width gives the original-color
unconditional covariance floor by total covariance. Choose R once so
the last error is less than half that floor. The core covariance is
then uniformly positive and its means remain bounded, exactly as
needed by v1's finite-dimensional binary affine coercivity. The same
core works for both colors. No tiny color mass is divided by in the
final lower bound, which is proportional to pi_0 pi_1.

On that compact core, the Student kernel dominates
c epsilon^(beta-m) k_1(y). Apply this inequality to the nonnegative
squared loss BEFORE taking the affine optimizer, and integrate in y.
This is unchanged from v1 and proves CCA1 under the weaker premise.

## Actual per-birth source tightness is sufficient

FPC7's first-event formula gives the source time density as a bounded
incoming intensity times the original pre-source path law, with
first-event survival retained. For NLA's rate g(V), restrict the lower
mass estimate to a fixed velocity ball on which g has a positive
minimum. The original compact-start tail, earlier-event probability
bounded by g_max times the source-strip length, and the paid gray/box
losses leave structural per-color mass on the same fixed strip.

The spatial moment numerator at each source time is bounded by g_max
times the original conditional-color spatial p_0 moment, with
0<p_0<min(1,sigma). Dividing by the DECLARED per-s source lower mass
gives uniform source tightness at almost every original S. This is
not normalization of an arbitrary rare event. The exact product
receiver changes from r to eta under the natural transform, leaving
the birth spatial/color/time marginal unchanged. The full natural
postbirth velocity moment and X'=V propagate that weak spatial
moment to the fixed observation strip.

Thus omega(R)<=C R^(-p_0) is an available native bound; no stronger
spatial moment or compact first-source support is asserted. The
frozen FPC and NLA sources were read in full for the CND audit and
checked again against this use.

## The current corollary has not been broadened by implication

CCA2 invokes OGC3 only under ALL of OGC's spatial and velocity
hypotheses. Spatial tightness alone does not prove the spatial beta
moment used there. The revised statement and its final caveat retain
that limitation explicitly. BAM supplies a different anchored
conditional-moment theorem; it does not retrospectively change the
premises of the OGC corollary.

No gap was found in this extension. The Student-tail lower risk remains
compatible with the existing logarithmic fine upper budget, so the
target-facing coarse/fine gate is still open.
