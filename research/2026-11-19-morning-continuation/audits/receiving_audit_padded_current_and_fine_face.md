# Independent audit of the padded current and fixed-stage fine face

Date: 2026-11-19 UTC. Auditor: /root/receiving.
Candidate: **PFC32**, version 1.1,
../notes/alternative_actual_padded_posterior_feedback_law.md,
exact Git blob **1564ce77441c9849912e893879daee284b4f9298**.
Review scope: Sections 7--8 and their actual-law/moment interfaces.
Verdict: **NO_GAP_FOUND in this stated review scope.**

The complete version-1 source was read, followed by the complete
version-1.1 qualification and confirmation that its displayed
equations are unchanged. The exact physical-current identities,
padding cost, source absorption, and fine estimator were reconstructed
independently. Sections 3--6's construction and folded-source theorem
are explicit inputs to this scoped audit, not independently certified
here; those have separate root/native reviews.

## 1. Padding is an actual extra population

Let \(P=K_h*\mu\), \(Q=K_h*\mu^F\), and
\(\widetilde P=P+\delta R\). The auxiliary population has mass
\(\delta\), actual constant row \(q_{\rm lo}\), and constant label
zero. Its first-label and second-label moments vanish. Thus the
unnormalized mixture risk is exactly
\[
       R_\delta=E_{\rm real}F^2-\int Q^2/\widetilde P.
\]
It is not the risk of a refitted real prior.

Using \(0\le Q\le P\), including the zero-density convention,
\[
 R_\delta-R_{\rm real}
 =\int\frac{Q^2}{P^2}\frac{P\,\delta R}{P+\delta R}
 \in[0,\delta].
\]
No inverse padding mass appears in this comparison. The inverse
\(\delta\) constants used for fixed-point existence in Section 4
are not inserted into this risk identity.

## 2. Exact baseline sign and coefficient

For a frozen label, differentiating
\(\int Q^2/\widetilde P\) in the moment direction gives
\[
        \int 2u\,\dot Q-u^2\dot{\widetilde P},
                  \qquad u=Q/\widetilde P.
\]
Both actual populations share the full \(q_{\rm lo}\) part
of their physical generators. Paired integration by parts
therefore makes the risk contribution from that part
\[
 q_{\rm lo}\int\widetilde P(y)
          \int |u(y+(0,w))-u(y)|^2\nu(dw)\,dy.
\]
There is no extra factor \(1/2\): the product carré-du-champ
identity already pairs the two increments. This verifies
PFC19's exact \(q_{\rm lo}D_{0,\delta,h}\) term.

Only real particles have excess rate \(\beta=q_M-q_{\rm lo}\).
For that part the same differentiation gives
\[
 \frac12\int\beta(t,z,w)
  \left[\delta_w^2(K_h*u^2)(z)
          -2\bar f_{\rm real}(z)\delta_w^2(K_h*u)(z)\right]
                       \mu_t(dz)\nu(dw).
\]
The conditional label here is precisely the real population's
actual conditional mean. The auxiliary zero label has not been
mixed into that coefficient feature. The observer being the same
in both moment equations is essential and is satisfied.

## 3. The one-row all-age current error

The common row is chosen from the aggregate
\(C_M=\int\omega(h)c_{M,h}\,dh\), rather than separately at
each observer age. Its excess is zero on \(C_M\le-\varepsilon r\).
Where \(C_M<0\) and the excess is nonzero,
\(-\varepsilon r<C_M<0\) and \(0\le\beta\le\Lambda\).
Consequently
\[
 \frac12\int\beta C_M\,d\mu\,d\nu
                   \ge-\frac{\Lambda}{2}\varepsilon\int r\,d\nu.
\]
The real prior has mass one. This proves PFC20, with no missing
factor \(W_\omega\): that weight was already included in \(C_M\).
The complete \(r(w)=\min(|w|^2,1)\) is integrable against
\(\nu\) for every \(0<\sigma<2\), including its outer tail.

When the observer's state-independent birth row is subtracted
from both actual moment equations, it subtracts the same
baseline Dirichlet form. If \(b_h(w)\le a_{\rm birth}<q_{\rm lo}\),
the retained form is bounded below by
\((q_{\rm lo}-a_{\rm birth})D_{0,\delta,h}\).
The auxiliary component has its own actual kinetic equation,
so this subtraction is valid for it as well. No assertion that
it follows the real excess row is used.

## 4. The real live source is still absorbable

The auxiliary label is constant and has zero live source.
For the real stopped label, NBC's conditional Jensen estimate
for the jump/source cross term uses the REAL observed mass \(P\).
Since \(P\le\widetilde P\), its score-energy bound is at most
\(q_{\rm hi}D_{0,\delta,h}\). A Young parameter chosen from the
positive gap \(q_{\rm lo}-a_{\rm birth}\) absorbs this into the
retained baseline form.

The remaining real drift and bracket costs are the same actual
native quantities appearing in PFC16. Integrating them over
the nonnegative age weight gives \(W_\omega\) times that source
budget. This is precisely the factor in PFC21. It is distinct
from the direct all-age selector error in PFC20.

The argument retains the original equation tangent for the live
label and its true exit postvalue. It does not replace either
by the row used to optimize the posterior current. The original
negative conflict curvature remains in the source budget.

## 5. The estimator is uniform over the not-yet-constructed law

At fixed classical \(j\), use the estimator
\(f_j(t,Y)\) for the real label, with \(Y=Z+E_h\).
On the live event the label is \(f_j(t,Z)\), so the error is
at most the fixed global modulus \(\omega_j(|E_h|)\).
After the honest exit, both the frozen label and the estimator
lie in \([0,1]\), so their squared error is at most one.
Bayes risk is no larger than this estimator risk. This proves
PFC22, even with slightly smaller harmless numerical constants.

The modulus term depends only on the fixed classical function
and the observer noise, not on the final actual phase law.
The noise tends to zero in probability, and the modulus can be
bounded by one. Hence that term can be made arbitrarily small
before constructing the feedback law.

Shrinking the observer age does NOT remove the displayed
exit-probability floor. That term is retained and is paid
separately by CPB's uniform row-window exit estimate. The
candidate's formula already keeps it.

## 6. Limit order and the remaining conclusion

Version 1.1 correctly distinguishes a fixed-\(j\) construction
from the native order. A floor \(h_f(j)\) chosen only from
the individual classical modulus need not be uniform as
\(j\to\infty\), and \(W_\omega\) may diverge along that choice.
No uniform native fine face is certified merely by the
fixed-stage estimator. The entire schedule and every weighted
error would have to be checked separately.

Thus the scoped conclusions are an exact padded physical
current, its explicit aggregate-selector error, unchanged
same-law source absorption, and a law-independent fine
estimator at each fixed classical stage. This does not remove
the original conflict-curvature term or establish the target.
No revision is requested for Sections 7--8 in version 1.1.
