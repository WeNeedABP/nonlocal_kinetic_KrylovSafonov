# Audit of the actual receiver-core mirror gain

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Outcome: **NO_GAP_FOUND in the stated receiver-core and conditional scope.**

## Exact reviewed versions

- Candidate: `notes/mollification_receiver_core_mirror_gain.md`, RCG34 v1,
  Git blob **6b55bc9f7bce0d1f69cb29620b80c5c61634ab29**.
- Reverse conditional source: `notes/duality_reverse_stein_endpoint_concentration.md`,
  RSC34, Git blob **0944bb2e065fb091e634f7746d395871bbfa8c9e**.
- Mirror geometry: `notes/mollification_mirror_schur_two_mark_geometry.md`,
  MSG34, Git blob **616a33b81a313985455bd5f4588a0ac6f3de2456**.
- Original SDR construction: `research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`,
  Git blob **ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4**.

The candidate and RSC34 were read completely at these versions. MSG34 and
the original SDR source were previously read completely in this window;
the separate exact-version MSG34 audit is
`challenge_audit_mirror_schur_geometry.md`, blob
**0ed28d59e93046dcd56fecde3f2e6e4b041dbdf2**.
This review reconstructs the conditional endpoint argument and all new
receiver-weighted clock integrals. It does not import a Markov property
of the limiting SDR process.

## 1. Reversal and the correct noise coefficient

Stationarity and reversibility identify the entire reversed path law
with the forward stationary OU martingale-problem law. Therefore the
reversed process satisfies the same martingale problem in its own
natural forward filtration, which contains its starting endpoint.
Variation of constants gives

    W_s-sW_1=sqrt(theta)s int_0^log(1/s) exp(u/2)dN_u.

The directional bracket bound is L theta s(1-s)|xi|^2. Conditional
exponential-martingale estimates hold given the reversed initial sigma
field, and hence given the actual endpoint W_1. A nontrivial initial germ
causes no problem. No statement that the increment is conditionally
Gaussian, or that the forward endpoint law given its full past is Markov,
is needed.

With q=Q(1-s), the exact projected identity is

    beta_q^2 Qs(1-s)
      =s S0/(S0+q) [D_q-K].

The actual bridge fluctuation belongs only to the mixed Schur term.
It has a structural coefficient independent of b. The candidate keeps
the future Gaussian coefficient b separate from C_b=C_*(1+b) on the
mixed fluctuation. This is essential and correct.

## 2. Conditional classifier and endpoint dilution

The deterministic conditional mean is

    x+beta_q[(1-s)v_pre+s v_post].

The two physical velocity bounds in C6 place this mean within
r max(V_pre,V_rec) of the physical spatial core. The stated separation
condition therefore permits a single nearest-set classifier. Conditional
on the actual endpoint, the Gaussian and reverse martingale estimates
give the sum of the two exponential errors in C7. Output Cauchy is then
applied on the fixed future-clock/current-Q/current-fraction fibre.
Taking square roots at this stage changes only the constants in the
exponents. It does not halve the subsequent stable-tail powers.

The bounded Gaussian-tilt original endpoint density is at most
C Q^(-d/2). Consequently each colour's actual receiving core mass is
bounded by C M min(1,V_rec^d Q^(-d/2)), independently of s. The geometric
mean of the two colour masses retains the FULL exponent d/2. No
intermediate velocity restriction, or dependence of the physical height
on a newly sampled receiver, is inserted.

The assumption that the incoming mass bound M holds on the retained
conditional carrier is used here exactly as stated. The conclusion is
not a transfer from an annealed mass bound to an arbitrary conditioned
law.

## 3. Original Palm integration and the two powers

The change eta -> q=Q-eta leaves d eta=dq and changes the original
positive integral to the reference weight

    w_V(q)=c_a int_q^infinity Q^(-1-a)m_V(Q)dQ.

Using the endpoint-density upper bound BEFORE this change gives

    w_V(q)<=C q^(-a)min(1,V_rec^d q^(-d/2)).

This step is an upper bound on the original law, not a factorization of
a posterior-weighted source.

For the future term, w_V<=Cq^(-a), the beta integral is Cc0^(-a),
and c0>=K/r^2. On K>h this contributes at most
(r^2/h)^a P(K>h). The MSG34 trimmed-largest-atom estimate then gives
C r^2(r^2/h)^(3a), as in C10.

For the mixed term, D_q-K<=r^2 min(q,S0). Put z=h/r^2.
Its event requires both q>z and S0>z. Since (q+c0)^(-1)<=q^(-1),

    int_z^infinity w_V(q)/(q+c0)dq
       <=C V_rec^d z^(-a-d/2),

and the bare original clock tail gives P(S0>z)<=Crz^(-a).
This proves C11 for all h>0. The resulting upper bound may be large for
small h, which causes no difficulty in the exponential layer-cake
integral. The total clock estimate C/r is also available as a cap.

For exp(-H/X), layer cake against a tail C X^(-k) gives a constant
Gamma(k+1) H^(-k). Keeping the score factor 1/(2b) yields exactly

    C M b^(3a-1) r^(2+6a) delta_x^(-6a)

and

    C M b^(-1) C_b^(2a+d/2) V_rec^d
        r^(1+4a+d) delta_x^(-4a-d).

Both displayed r-powers are strictly higher than 1+4a for every
a in (0,1), d>=1. This comparison is valid at fixed b, cores and spatial
separation; the candidate correctly retains all losses if those are
later varied.

## 4. The actual bridge and the retained tails

For the actual arithmetic-height martingale, conditional Jensen gives
the positive output-measure domination by the endpoint-feature-weighted
population on the SAME attached bridge. The classifier is applied after
this domination and after an actual endpoint core split. It is not
applied to an artificially truncated arithmetic conditional mean.

The C14 Hellinger decomposition keeps every omitted endpoint population.
The C15 pointwise inequality follows from

    1-sqrt((1-x)(1-y))<=x+y,  0<=x,y<=1.

It is consequently a valid linear source-payment interface if the bad
output density is pointwise dominated by an actual positive source in
the same channel. Such domination is not proved by the candidate and
is not assumed by this audit.

## Scope of the outcome

RCG34 removes the intermediate Stein-velocity tail and proves a strict
small-lag gain for a genuinely spatially separated, bounded physical
sender/receiver population on the original clock. It leaves native
spatial purification, the literal full receiver-tail/source allowance,
and the comparison with the actual coarse component unresolved. In
particular it does not justify integrating a fixed small omitted mass
against dr/r, replacing an unweighted source by a posterior-tested one,
or selecting diverging velocity cores without their V_rec^d cost.
