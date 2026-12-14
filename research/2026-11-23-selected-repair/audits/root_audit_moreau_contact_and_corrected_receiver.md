# Independent audit: Moreau weighted contact and corrected receiver

Date: 23 November 2026 UTC. Reviewer: /root.
Verdict: PASS for the exact statements and scopes below.

## Reviewed complete sources

- MTC37: notes/repair_moreau_weighted_contact_and_actual_price_triple.md,
  72ed19561763ce80ec94f08ae2715f0d2d899b37.
- QRR37 corrected version:
  notes/repair_quadratic_receiving_regularization_and_native_energy.md,
  e978ef57c3ccae83717a14998134b4a37c7ddf36.
- The exact recovered QRR predecessor is preserved in
  versions/repair_quadratic_receiving_regularization_c923c698.md,
  c923c698fbefd64fefff4700846ca58af9be53ed.

I read both complete proofs. In the original QRR statement I found a
coefficient typo in R1: the gap is c*g0+D^2/k, not
c*g0+(c/k)D^2. The current corrected source changes that formula and
explicitly records the correction. The author independently confirmed
the algebra. The lower-current bounds survive with their stated
constants, as checked below. This audit is for the corrected version.

## 1. Actual optimized source and the exact gap

Let k>0, c=(k+1)/k, m=2/p, r=v-s,
chi=B s^(m-2), and pi_s=2kr. The canonical source equation is
s+(B/k)s^(m-1)=v. Hence C=s^m B=krs and pi_eff=c pi_s.
With D=pi_s/2-s=pi_eff/2-v and
g0=(1-p)J+pC-s^2, direct expansion gives

    g=Psi-v^2=c*g0+D^2/k.

Both terms are nonnegative. This is also an exact check of the
normalization of the bounded effective price. The gap integral is
the full Moreau excess Q-int v^2; it is not a newly assigned resource.

## 2. Quadratic receiving regularization

For 0<eta<1 set K0=(1-eta)k. Expanding
Delta(v-s)=Delta v-Delta s and using the scalar quadratic inequality
gives

    P_Q>=c R_K0-c k(1/eta-1)|Delta v|^2,

where R_K0 is the exact receiving minimization with the added term
K0(x-s)^2. The minimization includes all receivers. The optimized
receiving x is bounded by s+r/(1-eta)<=v/(1-eta).

The pointwise base/colored Young inequality gives
R_K0>=-g0-D^2/(1+K0). To compare with the corrected gap, note

    c k/[1+(1-eta)k]
      =(k+1)/[1+(1-eta)k]<=1/(1-eta).

Thus c R_K0>=-g/(1-eta). At eta=1/2 the exact conclusion is

    P_Q>=-2g-(k+1)|Delta v|^2.

The constant 2 is independent of k. The native energy debit belongs
to the SAME newly constructed actual QSL law, where the integrated
Gamma_v budget has already been rebuilt. This bound has no small-mark
factor in its g term, so it is not alone integrable at zero and does
not close the full stable-current estimate.

## 3. Price-weighted contact without positive-time PBO

For this section fix k>=1, as in MTC. The canonical maximum bound
s<=1/c, total int r<=M/(k+1) and
int C<=M follow from the original source stationarity and homogeneity.
Put w=B^(-p/(2-p))=s chi^(-epsilon). For 0<=a<1,
split chi<=1 and chi>1.

For chi<=1, the factor
chi^(1-epsilon)-chi is bounded by C epsilon; s^(2-a)<=1.
For chi>1 use 1-chi^(-epsilon)<=epsilon log chi.
The identity C=krs and log chi<=log k+log(1/s), together with
the boundedness of s^(1-a)log(1/s), pays both pieces by
C_a p M log(e k), uniformly for the stated k>=1.
This establishes the stated pi_eff-weighted |w-s| s^(-a)
contact estimate. Since s<=u^alpha, the corresponding u^(-b)
version follows for b<alpha by taking a=b/alpha. No native
field derivative or auxiliary positive-time density was inserted.

## 4. The literal three-variable law and its margins

The material-price source/output law is pi_eff(z)mu(dz)rho_z(dy).
Appending the actual base posterior at y defines the stated
source/output/base-source triple. Conditional Holder gives its output
marginal at most 2P(y)dy, using sup s<=1/c; the appended base-source
marginal is consequently at most 2mu(dx).
Its sending marginal remains pi_eff mu<=2(k+1)v mu.

These are the precise marginals that pay the two native action ends.
They do not justify replacing qhat(z)=E_rho E_base q(X) by the
own-output posterior row evaluated at z. That replacement changes
the triple.

## 5. Raw selector identity and what remains unpaid

For the scalar raw linear program, the comparison identity retains

    pi*c_source+V(c_source)
      >=int rhat(A+pi*d)
          +(pi+lambda)(c_source-int rhat*d).

The pi part can use the actual bounded-price action budgets. The
lambda part has not been paid: a bound on pi_eff is not a bound on
the raw LP multiplier. I also checked that the formal differentiation
of r=v-s retains the quadratic penalty square rather than declaring
it a negligible price-weighted contact error.

Both results are useful exact interfaces. Neither supplies a complete
source-feasible rough-row comparison or the missing k-dependent
coercive reserve. The unrestricted target remains open.
