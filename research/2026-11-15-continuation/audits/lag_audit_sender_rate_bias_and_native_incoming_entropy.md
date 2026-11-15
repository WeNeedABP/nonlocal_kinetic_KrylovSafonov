# Fresh audit of the sender-bias / incoming-refit entropy balance

Date: 2026-11-15 UTC. Auditor: `/root/lag_flux`.
Verdict: **CHECKED / NO_GAP_FOUND**, within RBI's finite physical cutoff
and stated native-payment scope. The sender defect and FCL27 remain open.

## Binding and provenance

Candidate read in full:
`../notes/spatial_incoming_entropy_refit_reduces_to_sender_rate_bias.md`,
RBI v1, blob **9cac6d765e5de16cb2f9417efbdce98757891357**.

Inputs used at their exact versions:

- FCL v1 **c660ddcf041cbbd39a7383a1761c5e98a535857f**; my fresh
  audit **540c85143c4e219538c165671a4916a602a68ec5**.
- BPE v1 **1ac81b413e41d63945a4085f73d8ab642060fa73**.
- EGB v1 **a02cad54e21abbcb7efa8b671d65d4f724f5f842**.

Those inputs were reopened in full in the preceding FCL audit. I
independently reconstructed RBI's scalar algebra, exact forward-prior
identity, and even-score payment here. I had considered the possible
sender/receiver entropy decomposition before reading RBI, but did not
derive or contribute RBI4 or its payment to its author. This report is
not an audit of an unproved absorption claim.

## 1. Three priors and the exact signs

The means a^0, a^+ and u^+ have genuinely different definitions and are
kept separate. Both a means use the SAME sender posterior tilted by
c_e/cbar; only the evaluated native field changes from p to p_+.
The ordinary receiving u^+ is legitimate by FCL20. The joint convexity
comparison

```
sum_i d(a_i^+|a_i^0)
 <=E_(c_e/cbar)[sum_i d(p_(i,+)|p_i)|O]
```

therefore proves Diss>=0 without a probability-normalization assumption
on the two upper-cost coordinates.

I rederived the observed entropy from FCL19. For
`H_obs=int m sum_i phi(n_i/m)`, `phi(x)=x log x-x`, its m derivative
is `-sum_i u_i` and its n_i derivative is log u_i. The weighted forward
equation has p_(i,+) in BOTH incoming and outgoing terms. Hence its
jump contribution is exactly

```
int dJ sum_i [a_i^+ Delta log u_i-Delta u_i]
 =int dJ sum_i [d(a_i^+|u_i)-d(a_i^+|u_i^+)].
```

The native entropy derivative is Native minus the log p loss. Their
difference is V by conditional centering. Using

```
d(a^+|u)=d(a^0|u)+d(a^+|a^0)+(a^+-a^0)log(a^0/u)
```

gives
`V'=In+Diss-Out-Cross-Loss`. Integrating yields precisely RBI4:
`In+Diss+V(s)=Out+V(T)+Cross+Loss`. In particular the favorable Diss
and the birth face have the stated signs. No incoming rate-weighted
mean has been substituted for an ordinary posterior.

At fixed delta and eta all rates, fields and scores are bounded in the
relevant finite-measure integrations. FCL's L1 vector-measure chain
therefore justifies this calculation without spatial derivatives of u.

## 2. The cutoff-uniform cross payment is valid

At a sender O, the receiving factor g(Y_v+w)/g(Y_v) is common to every
latent e. It cancels EXACTLY in a_i^0. The remaining original multipliers
are even in w, so a_i^0 and ell_i=log(a_i^0/u_i) have jointly measurable
even versions. Structural ellipticity and positivity of p_i imply

```
(lambda/Lambda)u_i<=a_i^0<=(Lambda/lambda)u_i.
```

Thus the score is bounded independently of eta, the posterior density,
the observation noise and the physical cutoff. On deleted marks one
can set a_i^0=u_i; they contribute nothing.

The definition of a_i^+-a_i^0 rewrites Cross as the actual latent
sender integral of `c_e Delta_w p_i ell_i`. Pairing w and -w is legal
BEFORE the absolute estimate, because `q_e^orig ell_i` is an even
bounded signed original multiplier. This gives exactly one half of
that multiplier times D_g p_i. After inverse shear the latter is
`(1-2eta) D_(g_e)P_i` at the original actual sender. FCL10's complete
remaining-mark curvature pays it by C_R d_delta. There is no absolute
first-difference integral, small-mark rate factor, or coefficient
regularity premise in this payment.

The loss score log(p_i/u_i) is bounded by L_eta and its actual loss
measure is the native J_delta(P_i)dr. The same conditional loss budget
therefore gives RBI10 with the stated sign-independent absolute bound.

## 3. The terminal bound uses the raw face, not only its projection

The Bregman projection identity relative to observable h is exact:

```
E sum_i d(p_i|h_i)=V(T)+int m_T sum_i d(u_i|h_i).
```

Both terms are nonnegative. To check that its LEFT side is paid, one
must use FCL's raw native own-bit and harmonic fine estimates, not
infer it from the projected FCL25 inequality in the reverse direction.
Those raw estimates do give the needed bound: BPE11--12 yield a
`2 L_eta P_I` replacement error to the clipped immutable-bit vector,
and its Bernoulli divergence relative to h is bounded by
`(1-2eta)L_eta |U_delta-I|`. Conditional FCL10 and the literal FCL14
raw harmonic face therefore bound the raw entropy by
`C_R L_eta [d+C_(j,R)M delta^((2-sigma)/2)]`. This is exactly RBI11.

Combining this bound, the absolute cross/loss payments and RBI4 proves
RBI12 with all original source, shear, anchor and physical-time
integrations retained. The optional BPE bound on Native and Diss is
consistent but is not needed for this implication.

## 4. Exact remaining scope

Out is a SAME-SENDER rate-bias entropy. If the actual row is observable
given O, it vanishes and the entire incoming entropy defect is paid by
native data. In the general hidden-row case its integral can carry the
full cutoff rate; RBI does not assign it a vanishing native budget.
The full-history filtering prior would be a different observation and
cannot replace RBI1's one-time prior.

Accordingly RBI supplies a new rigorous native cross payment and a
precise reduction of incoming refit to sender bias. It does not sign
FCL's uncolored current Z, absorb Out into its reference Bregman term,
or prove FCL27. Any next cancellation must retain those terms together.
