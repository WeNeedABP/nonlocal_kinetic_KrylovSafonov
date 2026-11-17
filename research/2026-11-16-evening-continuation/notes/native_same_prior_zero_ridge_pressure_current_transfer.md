# Same-prior zero-ridge transfer of the complete affine pressure current

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: **ZPT26**, version 1.
Status: complete scoped candidate; independent audit requested.
The immutable pressure current and literal source sign remain OPEN.

This combines the inherited HPG8 weighted-pressure transfer with MAL's
actual conditional covariance floor and ARS's residual-score identity.
The resulting comparison is for the COMPLETE ordinary affine transport
current at one unchanged prior and observation. It does not refit an
incoming source or prove a native fine face at a chosen noise scale.

## 1. Exact assumptions

Keep ZAF26 v2 and ARS26 v2: the SAME ordinary full natural law,
original immutable bit I, and actual harmonic field 0<=U<=1 before
its fixed future reward strip. Use the SAME raw-X Student observation
Y=X+epsilon Z. No law, time, birth record, or weighting is changed.

Let P be the conditional L2 affine projection onto the span of
1 and V, using this current prior. For any target G put

    F_G=P G,
    e_G=(1-P)G,
    R_G=E e_G^2,
    M_G=E[e_G^2 |A|^2],       A=V-E[V|Y].

The projection is linear in G. Put

    D=U-I,       |D|<=1,       delta=E|D|^2<=1.

Assume one uniform actual moment

    E|V|^p<=M_p<infinity,             p>4,             (ZPT1)

and the actual every-output covariance bound

    Sigma(Y)>=kappa Id,       0<kappa<=1.              (ZPT2)

MAL gives kappa=c Phi_sigma(epsilon), with a harmless reduction to
at most one. Its positive elapsed-time buffer is retained.
NML supplies ZPT1 in its direct range or after a fixed-dimensional
complete native rebuild. No source receiver moment or future-event
conditional law is substituted.

## 2. Zero-ridge weighted-pressure transfer

On one posterior fiber write

    d_y=E_y D^2,
    u_D=E_y D,
    c_D=E_y[(D-u_D)A],
    b_D=Sigma^(-1)c_D.

Schur and ZPT2 give

    |u_D|^2<=d_y,
    b_D^T Sigma b_D<=d_y,
    |b_D|^2<=kappa^(-1)d_y.                         (ZPT3)

Since e_D=D-u_D-b_D dot A,

    M_D<=3 E[D^2|A|^2]
           +3 int m d_y E_y|A|^2
           +3 kappa^(-1)int m d_y E_y|A|^4.         (ZPT4)

The boundedness |D|<=1 is essential in the following powers.
For the first term, Holder gives

    E[D^2|A|^2]
       <=delta^(1-2/p)(E|A|^p)^(2/p).

Conditional Jensen gives E|A|^p<=C_p E|V|^p. For the other two
terms, use d_y<=1 and Holder over the output distribution. In
particular,

    int m d_y E_y|A|^4
       <=delta^(1-4/p)(E|A|^p)^(4/p).               (ZPT5)

The second term has the stronger exponent 1-2/p. Therefore

    BOX:
    M_D<=C_(p,M_p) kappa^(-1) delta^(1-4/p).         (ZPT6)

As M_G is the squared seminorm of the LINEAR residual map
G -> (1-P)G in L2(|A|^2 dmu), this also yields

    |sqrt(M_U)-sqrt(M_I)|
       <=C kappa^(-1/2)delta^((1-4/p)/2).            (ZPT7)

This is exactly the HPG8 mechanism, now at zero Euclidean ridge
because the ACTUAL covariance lower bound replaces that ridge.
It is not a new abstract label-transfer principle.

The same proof with G=I and the zero target, using |I|<=1, gives

    M_I<=C kappa^(-1).                               (ZPT8)

This last bound is only a fixed-noise moment bound; it is not
linear in R_I and is not a signed transport estimate.

## 3. Complete transport-current difference

ARS's residual-score projection holds for every bounded target,
including D in [-1,1]. Thus

    E|grad_y F_D|^2<=C epsilon^(-2)R_D
                                <=C epsilon^(-2)delta,
    E|grad_y F_U|^2<=C epsilon^(-2)R_U
                                <=C epsilon^(-2).   (ZPT9)

The exact ordinary transport current is

    T_G=2 E[e_G A dot grad_y F_G].

Linearity gives the FULL difference

    T_U-T_I
       =2E[e_D A dot grad_y F_U]
          +2E[e_I A dot grad_y F_D].               (ZPT10)

No frozen coefficient, unchanged predictor, or dropped mixed refit
is hidden in this formula: both residual and predictor are refitted
at the SAME current prior.

Apply Cauchy--Schwarz to the two terms, then use ZPT6, ZPT8--9.
With

    a_p=(1-4/p)/2>0,

one obtains

    BOX:
    |T_U-T_I|
       <=C epsilon^(-1)kappa^(-1/2)delta^a_p.        (ZPT11)

The term with delta^(1/2) is dominated by the displayed one since
0<delta<=1 and a_p<1/2. This is an estimate of the actual pressure
CURRENT, not just of its potential or an unspecified weak pairing.

All factors are finite under the stated p>4 moment and positive
noise hypotheses. The actual full physical work is not replaced by
a fresh receiving Gamma(U) trace in any step.

## 4. Physical-time and retained-birth integration

Suppose the same bounds hold uniformly on a fixed pre-reward
physical strip J and define the genuine ordinary fidelity integral

    Delta_J=int_J E|U-I|^2 dt.

Applying ZPT11 at each t and Holder in time gives

    int_J |T_U-T_I| dt
       <=C_J epsilon^(-1)kappa^(-1/2)Delta_J^a_p.    (ZPT12)

The constant includes the fixed strip length and its uniform actual
moment bound. The estimate also holds after integrating a family of
normalized ORIGINAL birth fibers if the same floor, elapsed-time
buffer and moment constants apply and their actual source weights
are retained; Holder is then taken over that prescribed finite
mixture. This statement does not erase birth times or introduce
new births into an ordinary conservative cohort.

For native L1 fidelity, E|U-I|^2<=E|U-I| since |U-I|<=1.
Thus the actual native ordinary fidelity budget may be inserted
directly wherever its exact strip and cohort satisfy these premises.

This is not automatically a theorem for a count-reweighted or recent
population. Those populations require their own legal covariance
floor and source accounting. In particular a future-event-conditioned
law is not permitted.

## 5. Explicit polynomial schedules and their limit

For small epsilon define

    beta_sigma=min(1,2/(1+sigma)).

MAL implies kappa>=c epsilon^beta_sigma in every order, with the
extra factor log(1/epsilon) at sigma=1. Therefore ZPT12 gives

    int_J |T_U-T_I|
       <=C epsilon^(-1-beta_sigma/2)Delta_J^a_p.     (ZPT13)

If Delta_J is bounded by a small native number delta_nat and one
chooses epsilon=delta_nat^b with

    0<b<a_p/(1+beta_sigma/2),

the displayed current error tends to zero with the explicit positive
power a_p-b(1+beta_sigma/2). At sigma=1 the sharper estimate contains
the additional factor [log(1/epsilon)]^(-1/2).

This is ONLY an admissible schedule for this error term. It does
not prove that the same raw-position noise has the required native
fine face, nor does it replace a TBC or joint-copy observation by
raw position. Any complete argument must prove those face and
source requirements independently on this same law.

## 6. What this reduces, and what it does not pay

Combining ZAF's actual collision bound with ZPT12 replaces the live
pressure current by the immutable one with a quantified error:

    -dR_U/dt
       <=4 C_L R_U+W_U+T_I
          -(1/4)E[b_U^T Gamma_Q(V)b_U]
          +|T_U-T_I|.                               (ZPT14)

The physical row, work and coefficient b_U stay actual. There is
still no sign for T_I.

For a renewal source h^(-1)(B-nu), the exact source remains

    h^(-1)[R_nu-R_B-E_B(F_nu-F_B)^2].

ZPT does not compare the ordinary and incoming priors, and its
same-prior delta cannot be used to bound E_B of an error without
a separate incoming-law estimate. In particular no unproved
source cap or source density comparison has been inserted.

The result isolates a precise immutable pressure/face/source problem.
It does not establish the unrestricted Holder theorem or actual
two-color communication.

## 7. Provenance

- ZAF26 v2, d2c5c15fb8a85feff665ae64adb598835bb55ad9:
  exact zero-ridge current, source and actual coarse coercivity.
- ARS26 v2, 1d6a1b228045c2575974a15936762c43e79e1c7d:
  intrinsic residual-score identity and weighted pressure remainder.
- HPG26 v2, 3fb9425f337c5384ea615b9d7ca9849f0522181e:
  complete Section 4 read; HPG8 already proves the positive-ridge
  same-prior pressure-norm transfer by the SAME Holder argument.
- MAL26 v2, 339fb2fb8f461747a991a78c011f0af2b1660066:
  actual zero-ridge covariance input, with unchanged original colors.
- NML v2, 4e3c82f3e99140dcb5623cce6f500514d923e758:
  actual strict moment range and fixed-dimensional full rebuild.

Root independently reconstructed the weighted-error estimate and
requested this explicit current companion. Fourier also identified
HPG8 plus MAL as its correct antecedent. The scoped addition here
is the complete bilinear pressure-current comparison ZPT10--12 and
its fixed-noise / polynomial-error schedule, not a new source law.

Storage: GitHub blob only during the execution-server outage.
Root owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
