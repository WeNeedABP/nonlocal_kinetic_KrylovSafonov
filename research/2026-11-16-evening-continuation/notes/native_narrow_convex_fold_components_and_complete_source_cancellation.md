# Narrow convex fold components and their complete source cancellation

Date: 2026-11-17 UTC. Author: `/root/native_information`.
Identifier: **HCP26**, version 1.
Status: complete scoped component-production and source-ledger calculation;
independent audit requested. No native communication closure is claimed.

The SAME minimizing folded row gives a stronger input than arbitrary
harmonic U: two sufficiently narrow raw convex bit profiles have
positive absolute-curvature production on a fixed near-range sender
strip. Their derivatives vanish on the GSM gray band. The proof must
treat a jump across the central fold explicitly; the sign of A_q W
does NOT follow from the sign of A_q min(W,1-W).

The final calculation keeps the original product source, current
nonnegative predictor losses, and every physical/copy term. The
new production also occurs with the opposite sign in the source
commutator. The old-parent HWT pairing confirms that cancellation;
it does not independently pay the positive source contribution.

## 1. Original row, minimizing row and exact margins

Keep the original CPB classical W, pointwise comparison row
k^*(t,x,v,w) in [lambda,Lambda], and

    T_v W+L_(k^*)W=g_j,     |g_j|<=h_j                (HCP1)

on the ORIGINAL equation box. Here L_k=(1/2)int k delta_w^2 nu.
This comparison row is not a replacement for the actual law.
The actual smooth GSM row q_s is even, lies in
[lambda/2,Lambda+lambda/2], and on W<=1/4 or W>=3/4 is
within lambda/8 of

    q_fold=m-(Lambda/2)psi(D_H/[epsilon_sel(t)r(w)]),
    m=(Lambda+lambda)/2,    psi(z)=z/sqrt(1+z^2),
    H=min(W,1-W),         r(w)=min(|w|^2,1).          (HCP2)

For a structural L<infinity, chosen so that
psi(L)>=1-lambda/(4Lambda), the following actual-row margins hold
at every GOOD sender:

    D_H>= L epsilon_sel r  ==> q_s<=k^*-lambda/4,
    D_H<=-L epsilon_sel r  ==> q_s>=k^*+lambda/4.       (HCP3)

This is a pointwise mark statement. All exceptional small-selector
regions will cost C epsilon_sel r, which is integrable over every
mark, including the full tail. Set Qbar=Lambda+lambda/2.

Choose once and for all

    0<s0<=min(1/32,lambda/[64(Qbar+lambda)]),
    e0=s0.                                           (HCP4)

The small support depends only on the original structural tuple.

## 2. The complete one-hinge inequality

Let s in [s0/2,s0], h_s(u)=(s-u)_+, and fix a sender
a=W(t,x,v)<s with a>=-e0. Write the two receiving values as
b=W(t,x,v+w), c=W(t,x,v-w), without imposing any range
restriction on b or c. Define

    D=b+c-2a,
    P=h_s(b)+h_s(c)-2h_s(a),
    D_H=min(b,1-b)+min(c,1-c)-2a.                     (HCP5)

Because a<s<1/4, the sender is good and H(a)=a. Convexity gives
P=-D+J_s with J_s>=0; the concave fold gives D_H<=D.
We claim for some structural c0>0

    k^* D+q_s P>=c0 |P|-C epsilon_sel r(w).           (HCP6)

Here are ALL sign configurations.

1. D<=0. Then D_H<=D<=0 and P>=-D>=0. If
   D_H<=-L epsilon_sel r, use q_s>=k^*+lambda/4:
   k^*D+q_sP=q_s J_s+(q_s-k^*)(-D)>=c0P.
   Otherwise |D|<=L epsilon_sel r, and
   k^*D+q_sP>= (lambda/2)P-C epsilon_sel r.

2. D>0 and P>=0. Both contributions are nonnegative and
   q_sP>=(lambda/2)P.

3. D>0 and P<0, and BOTH receivers are <=1/2.
   Then D_H=D. If D_H>=L epsilon_sel r, use the low margin
   q_s<=k^*-lambda/4 together with D+P=J_s>=0 to obtain
   k^*D+q_sP>= (lambda/4)|P|. If D_H is smaller, then
   |P|<=D<=L epsilon_sel r and the required loss is integrable.

4. D>0 and P<0, and at least one receiver is >1/2.
   Say b>1/2. From P<0 each nonnegative hinge value is
   <2(s-a), so c>2a-s. Hence

       D>1/2-s,       |P|<=2(s-a)<=2(s+e0)<=4s0.

   Therefore
   k^*D+q_sP>=lambda(1/2-s0)-4Qbar s0>=c0|P|
   by HCP4. This argument allows arbitrarily large positive or
   negative receiving overshoots; it only restricts the SENDER.

This proves HCP6. At a>s, h_s(a)=0 and all second increments
P are nonnegative. Its physical transport derivative vanishes, so
A_(q_s)h_s(W)=L_(q_s)h_s(W)>=(lambda/4)int|P|nu.
For a<s, HCP1 and the derivative h_s'=-1 give

    A_(q_s)h_s(W)
       =-g_j+(1/2)int[k^*D+q_sP]nu
       >=c1 int|delta_w^2 h_s(W)|nu
                            -C(h_j+epsilon_sel).      (HCP7)

At the hinge itself use the convex chain rule. The smooth averaged
profiles below avoid assigning a pointwise derivative at that level.

## 3. Two smooth raw bit profiles

Take a smooth probability density rho supported strictly inside
[s0/2,s0], let sbar=int s rho(s)ds, and define

    phi_0(u)=sbar^(-1)int (s-u)_+ rho(s)ds,
    phi_1(u)=phi_0(1-u).                              (HCP8)

These functions are smooth, nonnegative and convex. They are
affine near the corresponding bits and for all more extreme raw
values, and vanish on the opposite side of their narrow support.
They satisfy

    phi_i(k)=1_(i=k),  k in {0,1},
    phi_0 phi_1=0,      Lip(phi_i)<=2/s0.              (HCP9)

They are NOT clipped to [0,1] outside the bit interval; RFO's raw
source moments pay their linear growth. Integrating HCP7 in s and
using |int delta^2 h_s rho|<=int|delta^2 h_s|rho gives

    A_(q_s)phi_i(W)
       >=c1 A_i-C(h_j+epsilon_sel),
    A_i=int |delta_w^2 phi_i(W)|nu(dw),              (HCP10)

for both i whenever the original equation box holds and
-e0<=W<=1+e0. The reflected proof for i=1 uses 1-W, whose
fold is the SAME H and whose original residual is -g_j.
There is no gray-band loss: where phi_i'=0 its convex receiving
term is nonnegative for the complete actual row.

The near-range SENDER restriction is essential. For example an
arbitrarily far negative sender and two very high receivers can
make D_H<0 and P<0 without a structural bound on |P|. AHB's
range envelope makes the restriction hold uniformly on each
prescribed polynomial compact phase box for sufficiently small
alpha, but small mass outside that box is not a derivative bound.

## 4. Current nonnegative predictor losses and natural correction

Use the exact CURRENT immutable SOURCE posterior Z and joint-copy
tests of FPT9. Let

    a_0=B_Z=E_copy|Z Psi|^2,
    a_1=B_Z+A_Z=E_copy|(Id-Z)Psi|^2.                  (HCP11)

Both lie in [0,1]. They are the actual Brier losses at the two
bits, including the receiving feature and the joint copy. For an
optional 0<kappa<=1 set theta_i=a_i+kappa and

    ell_kappa=sum_i theta_i phi_i(W)-kappa.            (HCP12)

At W=I this is EXACTLY the original matrix Brier loss: the extra
kappa cancels because precisely one phi_i(I) is one. Thus

    ell_kappa-ell_I=sum_i theta_i[phi_i(W)-1_(I=i)].    (HCP13)

Its source L1 error is O(delta), uniformly in kappa, by RFO. The
same raw higher moments justify the polynomial old-parent tests.
Adding kappa is only a test-loss device; it changes neither the
source, the actual law, nor the original immutable predictor Z.

With D_Q=partial_t-partial_tau+v grad_x+L_Q, the COMPLETE
natural product rule is

    D_Q ell_kappa
      =sum_i phi_i(W) D_Q a_i + P_kappa,
    P_kappa=sum_i [theta_i A_Q phi_i(W)
                              +Gamma_Q(a_i,phi_i(W))],
    A_Q phi_i=A_(q_s)phi_i+C_g phi_i.                 (HCP14)

No copy term is omitted: the time/copy derivative of the full
averaged coefficient is in D_Q a_i. The physical receiving
feature is also retained there and in Gamma_Q.

For an honest full-source formulation define

    E_i=[c1 A_i-C(h_j+epsilon_sel)
                              -A_(q_s)phi_i(W)]_+.    (HCP15)

HCP10 says E_i=0 on its exact original-box/near-range scope.
It does not say its integral on the complement is small. WMC
on the FULL eta source, with epsilon a small structural multiple
of kappa, and the distinct g/eta raw bounds from RFO, gives

    int_B P_kappa
       >=c kappa sum_i int_B A_i
           -sum_i int_B theta_i E_i
           -C int(h_j+epsilon_sel)
           -C kappa^(-K)(1+M)^K delta^b.             (HCP16)

Here b>0 and finite K are structural, M is a polynomial bound
for the receiver Lipschitz norms of a_i, and all integrals use
the unchanged finite source/time measure. WMC uses the small-mark
part of A_i, leaving the remaining positive curvature untouched.
The exponent b can be the smaller of the RFO velocity-weighted
test exponent and sigma/(d+2sigma). No sharp power is needed.
All fixed-j quantities are finite; the inequality also holds
with nonnegative truncation/limit conventions if the right side
is meaningful. In particular E_i is NOT removed by small tail mass.

## 5. Full physical/source identity and the exact cancellation

Let B be the ordinary literal source, with old velocity p, new
receiver v, and the same physical time. For every smooth test
ell the exact forward identity along tau=T-t is

    (d/dt)<B,ell>=<B,D_Q ell>+C_B[ell],
    C_B[ell]=E_(mu tensor eta)[(p-v)grad_x ell-L_Q ell]. (HCP17)

If the recent law nu_h is used instead, its full physical test
identity is

    (d/dt)<nu_h,ell>
       =<nu_h,D_Q ell>+h^(-1)<B-nu_h,ell>-<E_exit,ell>.
                                                               (HCP18)

The exit term, if present, is at the ACTUAL receiving state and
includes any age-zero birth sink. No surviving-row lower bound
has been inserted. HCP18 is a test identity; stationarity for a
different optimizer is not assumed. In particular the displayed
Z remains the source optimizer unless explicitly changed.

Put e_i=phi_i(W)-1_(I=i) and P_kappa as in HCP14. Subtract
the immutable bit loss from HCP17. The exact physical difference is

    D_Q(ell_kappa-ell_I)
                         =sum_i e_i D_Q a_i+P_kappa. (HCP19)

For the commutator, expand all product rules before estimating:

    C_B[ell_kappa-ell_I]
       =sum_i E_B e_i[(p-v)grad_x a_i-L_Q a_i]
        +sum_i E_B theta_i T_p phi_i(W)-E_B P_kappa.  (HCP20)

This is EXACT. It follows by writing
(p-v)grad phi_i=T_p phi_i-T_v phi_i and retaining the
mixed Gamma term in L_Q(theta_i phi_i). There is no refitted
or independent parent in this calculation.

The first term is a positive-power native error under the same
polynomial test bounds as FPT/RFO. The SECOND is the legal
old-parent HWT pairing. Its raw stopped process phi_i(F_raw)
has paid drift: convex Tanaka bounds its nonnegative compensator
by endpoint near-bit error, raw drift and raw overshoot, and its
jump square is bounded by Lip(phi_i)^2 times the raw square.
Thus RFO's old-parent argument applies, with the exact endpoint
primitive or compact time support retained. It yields

    int C_B[ell_kappa-ell_I]dt
       =-int_B P_kappa + (paid signed test/endpoint error). (HCP21)

Consequently a positive production lower bound such as HCP16
does give a corresponding NEGATIVE bound on this commutator.
But in HCP17 the physical term contains PLUS the SAME P_kappa.
They cancel. On the reverse characteristic both signs reverse
together; no favorable extra source sign survives.

Adding HCP19 and HCP20 makes the cancellation explicit:

    (d/dt)<B,ell_kappa-ell_I>
      =sum_i E_B e_i (partial_t-partial_tau+p grad_x)a_i
        +sum_i E_B theta_i T_p phi_i(W).              (HCP22)

This is precisely the derivative of the small source primitive,
with the old-parent test rule. Returning to the immutable loss
therefore gives the SAME OPJ old-parent transport flux and copy
term. The current calculation does not independently bound that
flux. The stronger folded component structure is real, but this
source-plus-physical substitution alone restates OPJ.

## 6. Provenance and exact remaining use point

The complete CPB/RRP/GSM inequalities, FPT26 v2, and RFO26 v2
were read in this derivation. The relevant frozen inputs are:

- CPB 9c264371414cff9e6206dfe9c9abb6c36147c00d;
  GSM v2 56bc611c05c4d75045a0b37a1f0ff2e354fced1a.
- FPT26 v2 52a197b9a4504b19e272aa8375aeb26b85d99c35;
  WMC26 v1 0f49016f992df19e9c2fb30a751ba2455959d3b1;
  RFO26 v2 9cb41c9b9d249cdee8f303a237954563ebefd410.
- OPJ26 v1 36e00215160bb55da97a55693c30b985670bebc5.
- DCP26 v1 69f30d2c08fef67dfab53908c2638bd91c4e1ecb supplies the
  earlier disjoint convex-pair idea for harmonic U; HCP's new
  pointwise input is the SAME minimizing raw-fold row and the
  structural narrow-support hinge calculation.

The parent supplied the adverse crossing-case geometry in HCP5--6
after the author identified that the naive sign of A_q W was
invalid. This co-development must be disclosed in the audit.
No global receiving-energy or entropy premise is imported.

Two distinct obligations remain: control of any original-box/
far-range defect if one uses HCP16 globally, and, even if that
defect is paid, a genuinely new pairing of the literal parent
flux that does not merely cancel P_kappa through HCP20. Neither
is hidden in the displayed positive component production.
