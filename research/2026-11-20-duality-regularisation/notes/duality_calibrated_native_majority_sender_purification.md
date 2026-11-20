# Native majority relabelling on the calibrated original sender carrier

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **NMP34**.
Status: exact finite-native/ordered source purification. It constructs
nonnegative physical majority cohorts with a bounded own-height budget.
It does not subtract a minority fraction from physical rate measures,
and it does not turn a time-erased occupation floor into same-time
communication.

Version provenance: the first independently reviewed exact source
**192b095f9f2588c29c289a1af9ce949f163ef5d2** is preserved in
`versions/duality_calibrated_majority_purification_192b095f.md`.
The current revision makes the prefix's source-horizon restriction
explicit; no estimate or other experiment has changed.

Complete sources read: SHS34
**0ddfcfc7eb8586835fb960a6539e83c024688fa4**, SHM34
**b59e8052e8ea0154f106f08572b0ac8d742162dd**, NSW34
**6bc2fc1ac33733a9c7648e3db8fc3568e0d1b5c0**, literal ZBU32
**13364903477669cc33c67f721b252a011b191c57**, and SCV34
**d1428e7924750c3e4a340ed02be04f51b50b05ec**. The OJD comparison
uses its exact source **1ae2662f9af83a633d39a78b2e6177c4411e6ba3**
and independent audit **1035e8554aa9e1e9d00c2e4c042ab06c06bfdb8a**.

## 1. Retain the literal native field and all its paid corrections

Use SHS's calibrated actual family, total initial mass one, time horizon
T, d=alpha^(-kappa), 1/2<kappa<1, and the live source box contained in
the region where W_j approximates the sharp U. Write

    w(t,z)=clip(U(t,z),0,1),
    mu=mu_0+mu_1,
    F_i,j=H_i,j+P.

Choose 2alpha<beta_P<min(1,sigma). On the live source box, the full
literal ZBU formula and |W_j-U|<=delta_j give

    |alpha H_i,j(t,z)-|i-w(t,z)||
           <=C alpha[1+P(t,z)]+C delta_j.             (N1)

Here the estimate includes the actual G_i barrier and the source-box
cutoff correction. To check it, ZBU nonnegativity gives
-G_0<=U<=1+G_1, hence clipping U changes its own linear height by at
most the positive parts of these barriers. Moreover

    |G_i|/alpha<=C[1+log(2+|z|)](1+|z|)^alpha
                 <=C_beta[1+P(t,z)],

uniformly for alpha below a fixed fraction of beta_P. The source-box
outer cutoff is just its declared classical error. No estimate on an
arbitrary high-rate receiving field has been substituted for N1.

SHS gives int H_I<=d+C and int P<=C on this actual live carrier.
Taking the prescribed j limit at fixed alpha, N1 implies

    E int_live |I-w(t,Z_t)|dt<=alpha d+C alpha.        (N2)

All expectations here include the original cohort masses. The argument
below is equally valid with the live occupation expressed as measures.

## 2. Equality stability identifies a genuine physical majority

Apply the same current-coordinate fine observer K_e to mu_i. At output
y write a_i=K_e mu_i, a=a_0+a_1, pi=a_1/a, m=min(pi,1-pi), and choose

    B(t,y)=1_{pi(t,y)>=1/2}.

At a=0 its value is irrelevant. The symbol B here is the binary
majority test, not SHS's integrated minority mass. SHS states

    int a m=alpha d+O(alpha),
    int a|m-theta|^2<=C alpha,
    theta=alpha d/T.                                 (N3)

Couple each original sender Z with Y=Z+observer noise, retaining I.
The sharp same-time native modulus and SHM's actual noise moment give

    E int |w(t,Z)-w(t,Y)|dt<=C e^(alpha/sigma).        (N4)

Choose the declared fine e so this is o(alpha), as in SHM. No posterior
noise estimate is assumed; N4 is integrated on the original source.

Conditional on Y, the exact binary loss identity is

    E[|I-w(t,Y)| |Y]
       =m+(1-2m)|w(t,Y)-B(t,Y)|.                    (N5)

N2--4 therefore bound the nonnegative integral of the second term by
C alpha. On m<=1/4 its coefficient is at least 1/2. For small alpha,
theta<=1/8, and N3 bounds the output mass of {m>1/4} by C alpha.
Since the remaining factor is at most one, we obtain

    int a|w(t,Y)-B(t,Y)|<=C alpha,
    E int |w(t,Z)-B(t,Y)|dt<=C alpha.                 (N6)

Define the PHYSICAL sender tag

    J_0(t,z)=1_{w(t,z)>=1/2}.                         (N7)

It is a Borel function of the actual current source and physical time.
For a binary B, |J_0-B|<=2|w-B|. Also min(w,1-w)<=|w-B|. Thus

    E int |J_0(t,Z)-B(t,Y)|dt<=C alpha,
    int min(w(t,z),1-w(t,z))mu(t,dz)dt<=C alpha.      (N8)

The first statement is agreement with the observed majority. It is NOT
an assertion that the original bit I agrees with J_0 to O(alpha): its
disagreement can and in the calibrated example does have size alpha d.

## 3. The new nonnegative cohorts have a bounded own-height resource

Define, at each sender time t,

    mu_tilde_i(t,dz)=1_{J_0(t,z)=i} mu(t,dz).         (N9)

These are nonnegative measures on exactly the original summed physical
sender carrier. No signed inverse binary channel or subtraction from
the rate measures is used. By N1 and N8,

    sum_i int F_i,j(t,z)mu_tilde_i(t,dz)dt<=C.        (N10)

Indeed the principal own linear height is now
min(w,1-w)/alpha; all barrier and coercive corrections were paid in N1
and SHS. The actual fine observed quadratic overlap of these relabelled
senders is at most their Bayes error under the classifier B(t,Y), hence

    int M(K_e mu_tilde_0,K_e mu_tilde_1)dt<=C alpha.   (N11)

The new tags retain both integrated masses. The deterministic triangle
inequality gives

    E int |I-J_0(t,Z)|dt
       <=E int |I-w(t,Z)|dt+int min(w,1-w)mu
       <=alpha d+C alpha.                          (N12)

Thus on a fixed interior time interval, each new tag has the original
cohort mass-time up to O(alpha d), after the SHS actual exit error is
removed. The same SHS P resource provides compact phase localization
for their integrated sender masses.

## 4. Freeze the new tag on each original prefix

Fix h>0 and restrict sender times to [0,T-h], or to a fixed interior
time weight whose h-shifts remain inside the original source-valid
horizon. All sender-time integrals in N13--14 use that restriction.

For each sender time t, sample (Z,J_0(t,Z)) from N9. Now KEEP THIS TAG
FIXED and evolve the original bounded finite-annulus reference at the
original calendar time, with its own true source-box exit. The two new
cohorts use the same original row. This is an ordinary legitimate
initial relabelling before an original prefix, even though the tags
used for different restart times need not form one continuous labelled
history on the earlier optimized law.

The selected receiving field is the fixed F_{J_0}, one of the original
two fields. Original stopped Dynkin, its uniformly bounded source, and
the full outside-annulus source approximation imply

    int dt E_(mu_tilde(t)) F_(J_0)(t+s wedge exit,Z_(s wedge exit))
                                          <=C+C s+o_j(1). (N13)

In particular averaging 0<=s<=h costs C h. No derivative of the
discontinuous selector J_0 is taken: it is frozen before the prefix.
SHM's global pair inequality at the common future physical time then
gives, for the fine common phase observation of these new prefix laws,

    int dt (1/h)int_0^h M(K_(t+s)nu_tilde_0^(t,s),
                           K_(t+s)nu_tilde_1^(t,s))ds
                                                     <=C alpha. (N14)

All bounds retain true prefix exits. They are absolute purity estimates
for the NEW labels; they do not identify their entropy excess with the
old-label excess in OPE.

## 5. Exact remaining kinetic obstruction

This construction removes the existing minority level from the new
sender cohorts honestly: their own-height budget is structural, and
their observed ambiguity is O(alpha), even though the old-label risk
has size alpha d. It supplies a nonnegative candidate for an original
prefix spatial-purification or communication argument.

In one spatial dimension OJD can be restarted with these frozen tags
and integrated over t, after the compact source localization above.
It yields its actual time-erased spatial floor at order h^(2+sigma).
N14 still retains both prefix age and velocity. As explained in OPJ34,
concavity and data processing do not convert that floor into a lower
bound for N14. A true temporal-majority/kinetic regularization estimate
remains necessary. Neither a target resolution nor an illicit signed
decontamination of the original rate measures is inferred here.

