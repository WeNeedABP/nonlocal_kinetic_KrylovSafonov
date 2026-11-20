# Independent reconstruction of the reverse-endpoint Stein concentration

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.

```
CANDIDATE_VERSION:
  notes/duality_reverse_stein_endpoint_concentration.md
  Git blob 0944bb2e065fb091e634f7746d395871bbfa8c9e
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-agent complete-source reading and independent reconstruction
  from the complete original SDR source ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4.
  Not formal verification.
SCOPE_CHECKED_AND_NOT_CHECKED:
  RSC1--14, exact conditional endpoint direction, original-atom attachment,
  projected noise scale, Jensen feature domination and receiver mass bound.
  No lower conditional transition kernel, native spatial purification,
  full receiving-tail payment or target proof is checked/claimed.
VERDICT:
  NO_GAP_FOUND in that auxiliary scope.
ISSUES:
  None found. The no-b part of the reverse bridge noise must remain, as
  the candidate correctly does in RSC10.
MOST_FRAGILE_STEP_RECONSTRUCTED:
  Full path reversibility transfers the martingale problem to the reverse
  natural filtration; conditioning the initial endpoint after the
  exponential-martingale estimate does not need Markov uniqueness.
```

SDR3--5 supplies stationary reversible PATH laws after one joint-parameter
limit, not merely symmetric two-time covariances. Consequently R_t=Z_-t
has the same forward stationary law and satisfies the exact OU martingale
problem in its natural filtration. Retaining only R_0 in the initial
conditioning is legitimate. A possible larger initial germ can first be
kept and then averaged out.

Variation of constants and the genuine transported variance theta give

    W_s-sW_1=sqrt(theta)s integral_0^(log(1/s))exp(u/2)dN_u.

Its scalar directional bracket is bounded by
L theta s^2 integral_0^(log(1/s))exp(u)du
=L theta s(1-s). Conditional exponential-martingale/Novikov localization
therefore gives the stated mgf and subGaussian tails. No Gaussian
transition density and no differentiable/Markov version of the original
Stein bridge is inferred. Endpoint exceptional sets are harmless under
SDR's actual endpoint disintegration, with deterministic fraction or
fraction-integrated use justified by Fubini.

The original exogenous Q and transported theta are not conflated:
their structural comparison is exactly what moves theta into C_*.
The attached path kernel depends only on its original row and receiver;
retaining incoming history and full exogenous clock does not add a new
physical endpoint condition or change its source law.

In the regressed observation, beta=S1/(S0+q). Its receiver mean is
x+beta[(1-s)v_pre+s v_post]. The remaining bridge fluctuation obeys

    beta^2 Qs(1-s)
      =s[S0/(S0+q)](D_q-D_0)<=D_q.

The independent Gaussian contributes 2bD_q; the bridge contributes a
structural multiple of D_q, without b. Thus RSC10 and the bounded
sender/receiver classifier are correct. The sharper displayed identity
also shows that the no-b fluctuation belongs only to the mixed
current/future part, which can be useful in the subsequent mirror split.

Conditional Jensen is applied to the ACTUAL arithmetic conditional mean
before the independent Gaussian is averaged. Its right side keeps the
actual endpoint height and the actual intermediate bridge jointly.
This is a positive measure domination and permits the reverse conditional
tail calculation; it does not freeze the height at the sender.

Finally the original Gaussian-tilted endpoint density has supremum
C theta^(-d/2)<=C Q^(-d/2). Integrating over a true receiver ball of
volume O(V_*^d) proves RSC14 uniformly in the sender. Features bounded
by one preserve this bound. This is the correct factor to retain in the
Q,eta carrier before Palm reduction; it is not a new conditional source
inequality. All omitted actual receiver populations remain to be paid.
