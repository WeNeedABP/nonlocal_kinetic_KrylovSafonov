# An honest early operational tag reserve from a frozen-parent exponential lift

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **EOT34**.
Status: exact source construction, reset estimate, and original-Palm
allocation on fractions with a fixed positive remaining fraction.
This is not an estimate of the unmodified matrix residual by itself.

Complete inputs read: SFC34 **b622efc540fd05f7e3aac9dc29f23d4f1f0104e3**,
SET34 **1a9868ad67288b18aa07f56938ca6051b533b6a8**, and FFD34
**73931ea9295ced3453f43d54e14657756b0ed325**. The initial coefficient
reserve and its true entrance-to-base transfer are ICT34
**a97d3c4f2f1ddf36b37a8a6e6662cb5790ef5a33** and JKT34
**dfaada24738f9608d8d816efbbb89f748d158a39**. Their natural-row weight
transfer is NWR34 **21e0484631d5216766e826dd559df0c9dcd269f3**.

## O1. Actual auxiliary experiment and an incoming tag

Fix one actual physical parent law, a current original residual mark
Q, and its strictly remaining future Gaussian base C. Let c0>0 be
the associated scalar Schur complement. These are the SAME parent,
clock and base observer used by SFC; an inserted mark is not used to
reweight the physical parent law.

Let g_i(s)>0 be the two actual operational features on the residual
bridge, with their actual semimartingale source and current. They may
be arithmetic inverse-power features or immutable floored labels.
The observation is the original mirror K_(C+bQ(1-s)DD^T), and its
operational Hellinger populations are n_i(s,y). For a common frozen
incoming tag h=h_Q(j), assume

    0<=h<=H<infinity.                               (O1)

The tag is measurable at the incoming source, before the auxiliary
bridge begins, and remains fixed along that bridge. It may depend on
the full incoming row. It is not a posterior quantity and is not
assumed independent of the incoming physical state or colour.

For a nonnegative deterministic fraction rate r_s=r_s(Q,C), put

    A_s=int_0^s r_l dl,        A_1<=L<infinity,
    gtilde_i(s)=exp(lambda h A_s)g_i(s), lambda>=0.  (O2)

All new tests below are the actual optimal tests of the MODIFIED
populations ntilde_i. The construction changes neither the original
physical endpoint law nor its branch probabilities.

## O2. Exact source and endpoint reset

Because h and A_s have no bridge martingale differential,

    d gtilde_i=exp(lambda h A_s)d g_i
                        +lambda r_s h gtilde_i ds. (O3)

Thus the original feature current and original feature source are
multiplied by the same positive factor. There is no extra Brownian
current. The new scalar source contributes exactly

    lambda r_s Mtilde_s(h),
    Mtilde_s(h)=sum_i int Ttilde_i(s,y)
          E[h gtilde_i(s)K_s(y-Z_s)]dy              (O4)

to the derivative of the modified Hellinger entropy. This is a true
operational posterior reserve on its own carrier.

At s=0, A_0=0, so the original entrance is unchanged. At the endpoint,
the covariance is the actual base C and the feature is multiplied by
the common frozen-parent factor exp(lambda h A_1). Concavity of the
Hellinger functional at the UNMODIFIED actual endpoint gives

    0<=Etilde_1-E_1
       <=sum_i int T_i^post E[(exp(lambda h A_1)-1)g_i(1)K_C]
       <=a(lambda,A_1,H) M_post(h),                (O5)

where

    a(lambda,A,H)=(exp(lambda H A)-1)/H
                         <=lambda A exp(lambda H A).          (O6)

For H=0 the statement is trivial; the expression has its continuous
limit when needed. The elementary bound used in O5 is
exp(lambda A h)-1 <= h[exp(lambda A H)-1]/H. The post test is the
actual unmodified endpoint-optimal test, precisely the one in SET.

Equivalently, the original entropy increment is the modified local
entropy increment minus the nonnegative endpoint reset O5. All
modified matrix, mirror, height-current and original source terms
must be retained. One cannot keep the new source O4 and replace its
other local terms by the unmodified ones without a further estimate.

For comparison only, positivity gives

    Mtilde_s(h)>=exp(-lambda H L/2) M_s(h).         (O7)

Indeed n_i<=ntilde_i<=exp(lambda H L)n_i and the tagged numerator
only increases. O7 does not identify the two optimal tests or their
other matrix terms.

## O3. A bounded-multiplicity early-fraction choice

Fix 0<eta<1 and choose

    r_s=Q/[Q(1-s)+c0] 1_(s<=1-eta),
    L_eta=log(1/eta),     psi_Q=Q/(Q+c0).           (O8)

Then

    A_1=log[(Q+c0)/(eta Q+c0)]<=L_eta psi_Q<=L_eta. (O9)

For completeness let x=psi_Q. The middle expression is
-log[1-(1-eta)x]. This convex function vanishes at zero and equals
L_eta at one, so it is at most x L_eta on [0,1]. Combining O5--9,

    Etilde_1-E_1
       <=lambda exp(lambda H L_eta)L_eta
                                           psi_Q M_Rpost(h). (O10)

The singular physical fraction leverage has been retained on the
left source in O4, while its reset has acquired the bounded incoming
weight psi_Q. No integral of an endpoint bound over all fractions
has been silently substituted.

## O4. Exact reset transfer and branch-rate accounting

SET34 on the same physical base proves

    M_Rpost(h_Q)<=4C_R M_pre(h_Q)
                 +4C_R H Ahat_G(kQ,C)+2H D_R(Q,C). (O11)

The tag stays h_Q even when the comparison Gaussian variance is kQ.
Here Ahat_G=A_G+D_G is the ONE complete common-Gaussian tangent
action, and D_R is SFC's genuine residual outgoing concavity gap.

Write B_lambda=lambda exp(lambda H L_eta)L_eta. Multiplying O11 by
psi_Q and integrating the ORIGINAL residual Palm rate gives

    int reset(Q) nu_a(dQ)
      <=B_lambda {4C_R int psi_Q M_pre(h_Q)nu_a(dQ)
                   +4C_R H k^a int Ahat_G(Q',C)nu_a(dQ')
                   +2H int D_R(Q,C)nu_a(dQ)}.      (O12)

The variance rescaling has used only psi_(Q'/k)<=1 and the exact
stable Jacobian k^a. The base is independent of the current inserted
Q in SFC, which is necessary here. In the physical rectangle the
left and the first and third right terms carry (1-c). The common-G
term must be compared with its original rate c, so its expenditure
coefficient is 4C_R H (1-c)k^a B_lambda/c. No rate is suppressed.

Suppose an already proved actual initial-tag reserve has coefficient
epsilon C_tag in front of

    (1-c) int psi_Q M_pre(h_Q)nu_a(dQ).             (O13)

Then choosing lambda so that
4C_R B_lambda<=epsilon C_tag/2 spends at most half of O13.
For fixed eta and structural H,C_tag,C_R, this permits
lambda=c_* epsilon. The common-G and D_R expenditures in O12 are
then small for epsilon small. The resulting retained reserve is

    c_* epsilon (1-c) int nu_a(dQ) int_0^(1-eta)
           Q/[Q(1-s)+c0] Mtilde_s(h_Q)ds,           (O14)

with its literal modified tests. If several potentials are combined,
O13 must be the reserve under the same final modified features/tests,
or a separate source-measure transfer must be proved. The mere
existence of a reserve in a previously modified experiment is not an
automatic license to allocate it here.

For the baseline tag h_Q=(theta/Q-c_-)^2, ICT+JKT+NWR provide exactly
a physical-base reserve of the form O13 in their matched experiment.
O12 is the additional operational reset calculation needed to use
such a reserve, but the combined modified experiment still has to
retain all of its new local terms as stated after O6.

## O5. Quantitative limits, including the full-fraction obstruction

This construction is different from an unproved pointwise comparison
of an operational tagged first variation with an endpoint one. It
creates a true scalar operational source and pays its reset through
the actual endpoint gap and common physical action.

It does not remove the small epsilon in O14. A fixed-size signed
matrix error is not absorbed merely because a matching tag reserve
has been created. FFD34 makes an ALREADY MATCHED original height
source negligible after any fixed inverse power of epsilon, but it
does not multiply independent matrix work by epsilon.

Nor may eta be set to zero in O8. Then A_1=log(1+Q/c0) is unbounded,
and O5 involves a genuine power (1+Q/c0)^(lambda H). The reset no
longer has the bounded original-Palm multiplicity in O12. A terminal
fraction argument, such as CWT's separately matched terminal profile,
or a different exact cancellation remains required. No such passage
is asserted here.
