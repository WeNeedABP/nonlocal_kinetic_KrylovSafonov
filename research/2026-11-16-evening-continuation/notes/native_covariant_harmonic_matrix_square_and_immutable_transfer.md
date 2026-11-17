# A covariant harmonic matrix square and its same-prior immutable transfer

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: CMH26, version 3.
Status: complete auxiliary candidate; independent audit required.
The immutable source-minus-square is retained, not assigned a sign.
Version 1 is preserved in versions/ at Git blob
ece10b6c64e45854f611956a78cc6b119b845232. Version 2 only renames
the native small error parameter to delta; d remains dimension.
Version 2 is preserved at 4b5083a2cd94140cd896a2dbe07b3de3a60bc4da.
Version 3 adds the exact-full-square corollary CMH20--22,
suggested by root and independently reconstructed here.

The orthogonal translation feature in TCM26 allows the ACTUAL
harmonic field U to replace the immutable bit in matrix regression
without a separate Gamma(U,psi) trace. The cancellation is exact
for every 0<sigma<2. A quantitative positive-error transfer back
to the immutable matrix ledger is proved below. Its price is a
polynomial observation-floor loss and 1/h, compatible with PRS.
It never asks for an instantaneous fresh receiving Gamma U bound.

## 1. Same-law data and notation

Keep the exact NLA bounded harmonic field before the fixed reward
strip:

    (partial_c+v.grad_x+L^g)U=0,  0<=U<=1,
    U(t,Z_t)=E[Y|F_t],
    E[(1+N_H)|Y-I|]<=C delta.                            (CMH1)

The SAME spatial reward Y, immutable bit I, original birth record
S, actual full natural row, and genuine eta-reset channel are
unchanged. Use the HVR seeded recent population nu_h and its
literal source B_c=m_c(dx)eta(v)dv, with kappa=1/h.
Assume 0<h<=1 and restrict to a fixed positive physical-age
strip c in [c0,c1] before the reward strip. The focal age is
tau=L-c in [tau_min,1], tau_min>0.

Use TCM's normalized trig feature, in dimension n=1+2d:

    psi(v)=(1,a d^(-1/2)(cos v_1,sin v_1,...))/sqrt(1+a^2),
    G(v)=psi(v)psi(v)^T,  |psi(v)|=1,
    psi(v+w)=T_w psi(v),  T_w orthogonal.                 (CMH2)

The copied output remains O=X+tau V+W_tau^copy, with exactly
TBC's kernel k_tau and a_tau=tau^(1+1/sigma). Let M(y) be its
uncolored G-moment density under nu_h. For F=U or F=I, define

    C_F(y)=E_(nu_h)[F G(V)k_tau(y-X-tau V)],
    M W_F+W_F M=2 C_F,  W_F=W_F^T,  0<=W_F<=I_n,
    V_F=E_(nu_h,copy)|[F I_n-W_F(O)]psi(V)|^2.            (CMH3)

Write R_I=V_I. The immutable risk is precisely TCM/SMB's risk.
V_U is a restricted vector least-squares risk; it is not being
called an ordinary scalar conditional variance.

All formulas integrate the unchanged law of S. Conditional on S,
the recent total mass is one. A zero-mass fiber before the fixed
cohort normalization can equivalently be omitted.

## 2. Exact native faces and a metric posterior-refit bound

For every symmetric contraction W,

    ||(U I-W)psi|^2-|(I I-W)psi|^2|<=2|U-I|.

Using the two minimizing competitors gives

    |V_U-R_I|<=2 epsilon(c),
    epsilon(c)=E_(nu_h)|U-I|.                            (CMH4)

Thus the established immutable fine and coarse faces transfer
after the same physical/birth averaging, by NLA22. No moment
matrix inverse occurs in this comparison.

Put E(y)=W_U(y)-W_I(y) and Delta C=C_U-C_I. Subtracting the
Sylvester equations, multiplying by E, and taking traces gives

    Tr[E M E]=Tr[E Delta C].

Because |E|_op<=1 and |psi|=1, integration yields

    int Tr[E M E]dy<=epsilon(c).                         (CMH5)

This does not give a uniform Euclidean predictor refit: the
conditional moment may be poorly conditioned. Section 5 pays
the needed refit using the ACTUAL phase-box lower bound and full
moments, rather than silently removing M from CMH5.

## 3. The exact covariant harmonic square, all stable orders

For a physical mark put

    Delta U=U(c,x,v+w)-U(c,x,v),
    Delta_w^cov W_F=T_w^T W_F(y+tau w)T_w-W_F(y),
    e_F=[F I_n-W_F(y)]psi(v).

Define

    Mcal_F=2 E_(nu_h,copy) e_F dot
                    PV int Q(z,w)(Delta_w^cov W_F)psi(v)nu(dw),

    Dcal_U=E_(nu_h,copy) int Q(z,w)
                |Delta U psi(v)-(Delta_w^cov W_U)psi(v)|^2nu(dw),

    Dcal_I=E_(nu_h,copy) int Q(z,w)
                                |(Delta_w^cov W_I)psi(v)|^2nu(dw),

    Ccal_F=E_(nu_h,copy) int A_0^copy ell_copy(w)
                           |[W_F(y+tau w)-W_F(y)]psi(v)|^2nu(dw),

    Scal_F=kappa[V_F-
                E_(B_c,copy)|[F I_n-W_F(O)]psi(V)|^2].   (CMH6)

The source uses the ACTUAL value U at its genuine receiver when
F=U. The natural row Q includes its canonical drift through the
symmetric-PV convention, equivalently NLA10's compensated form.
The exact ledgers are

    BOX: V_U'=Mcal_U-Dcal_U+Ccal_U+Scal_U,
         R_I'=Mcal_I-Dcal_I+Ccal_I+Scal_I.                (CMH7)

Here is the cancellation underlying the first identity. Freeze
the current symmetric predictor W in the envelope differential.
Orthogonality gives the receiving loss EXACTLY as

    |[U' I_n-W(y+tau w)]psi(v+w)|^2
       =|[U' I_n-T_w^T W(y+tau w)T_w]psi(v)|^2.

Its change is therefore the change of |e_U|^2 under the increment

    Delta U psi(v)-(Delta_w^cov W)psi(v).

Subtract its scalar U tangent 2 e_U dot psi(v) Delta U. The
remaining jump expression is

    -2 e_U dot (Delta_w^cov W)psi(v)
        +|Delta U psi(v)-(Delta_w^cov W)psi(v)|^2.

The tangent is canceled by the SAME equation GU=0, including
the natural drift. Reverse physical time changes the sign and
gives Mcal_U-Dcal_U. Focal transport cancels as in HVR. The copy
does not change U or V; its linear term vanishes by symmetric
least-squares stationarity, leaving Ccal_U. The envelope source
is exactly Scal_U. This proves CMH7.

In particular no estimate of Gamma(U,psi) has been used. Such
terms appear if one expands G(U psi) separately; orthogonal
transport cancels them in this exact norm-square chain. The
retained Dcal_U contains the FULL Gamma U term since |psi|=1.
It is a covariantly transported square, not an assertion that
ordinary vector increments coincide with covariant increments.

At each fixed native classical index, U and the row have the
individual smoothness required by NLA. The small-jump squares
are integrable, the original even row pays the paired PV terms,
and all large natural rates are bounded. TBC/NCM bound first
and second predictor derivatives at a positive floor. These
facts justify CMH7 by mark annuli and bounded-test localization,
with every exit-causing receiver retained.

## 4. Native input estimates available on the entire recent strip

NLA19 and NLA22 give

    int epsilon(c)dc<=C delta,
    int epsilon_B(c)dc<=C delta,
    epsilon_B(c)=E_(B_c)|U-I|.                          (CMH8)

The recent work itself has the coarser, but useful, bound

    int E_(nu_h)Gamma_Q U dc<=C delta/h.                (CMH9)

For clarity, this follows directly from NLA21's exact adapted
weight L_h(c), not an instantaneous receiver trace. Pathwise,

    L_h(c)<=1+N_(S+c)/(a_* h).

The ordinary and counted bracket bounds in NLA6 therefore
give CMH9. Equivalently BAT26's entire positive receiving-age
bracket measure can be integrated against the exponential
age weight bounded by 1/h. Neither argument evaluates its
boundary density at age zero.

Fix p0 in (0,min{sigma,1}). BLC's moment argument gives a
uniform p0-moment for copied outputs of nu_h and B_c. We will
also use the large-physical-incoming copied measure

    Pin(dy)=E_(nu_h) int_(|w|>1) Q(z,w)
                            k_tau(y-X-tau(V+w))nu(dw)dy.         (CMH10)

It has uniformly bounded mass and p0-moment. Indeed

    int_(|w|>1)<v+w>^p0 Q(z,w)nu(dw)<=C<v>^p0.          (CMH11)

To verify the full tail, put f(u)=g(u)<u>^p0. It is integrable
because p0<sigma. Split its convolution with
1_(|u-v|>1)|u-v|^(-d-sigma) into |u|>=|v|/2 and
|u-v|>=|v|/2. The resulting bound is C f(v), with bounded v
handled by integrability and the mark cutoff. Divide by g(v)
and use the row upper bound. The x coordinate is unchanged at
the jump, and the copy has a bounded p0-moment. This proves
the stated moment bound without omitting the incoming tail.

## 5. A quantitative full-row refit estimate at polynomial floor cost

The following bound is intentionally nonsharp. It is sufficient
to show that the new matrix refit is a paid positive error for
a sufficiently slow polynomial floor. Put m=d+sigma and

    theta=p0/(12m+p0)>0,
    K=2(6m+2)(1+1/sigma).                               (CMH12)

Then, on the fixed strip,

    int E_(B_c,copy)|E(O)|_op dc
                               <=C tau_min^(-K)delta^theta,

    int E_(nu_h,copy) int Q(z,w)
           |(Delta_w^cov E)psi(v)|^2nu(dw)dc
                               <=C tau_min^(-K)delta^theta.     (CMH13)

Here is a direct proof, including the small eigenvalue issue.
The BLC actual phase-box proof applies to the trig chart using
the 2d+1 centers 0 and +/- (pi/2)e_j. Their features span R^n:
the opposite-point differences give each sine coordinate, their
sum minus twice the center gives each cosine coordinate, and
the center then gives the constant coordinate. Small fixed
balls preserve a positive Gram bound. Therefore, conditional on
each normalized birth fiber S,

    M(y)>=c a_tau^(2m-d)<y>^(-2m) I_n.                 (CMH14)

Let e_S(c)=E_(nu_h|S)|U-I|. The first two relative TBC scores
and its density supremum give, for k=0,1,2,

    |D_y^k Delta C(y)|<=C a_tau^(-d-k)e_S(c),
    |D_y^k M(y)|<=C a_tau^(-d-k).

Differentiate ME+EM=2Delta C at most twice and use the
positive Sylvester inverse with CMH14. This gives

    |E(y)|<=C e_S a_tau^(-2m)<y>^(2m),
    |D E(y)|<=C e_S a_tau^(-4m-1)<y>^(4m),
    |D^2 E(y)|<=C e_S a_tau^(-6m-2)<y>^(6m).            (CMH15)

For example the largest second-derivative term comes from
M^(-1)(DM)(DE), giving exactly the displayed last powers.
Globally one also has |E|<=1 and |DE|<=C/a_tau from NCM's
relative Sylvester estimate, which applies equally to C_U.

Fix R>=2. On |y|<=R and |w|<=1, the shifted segment stays
in |y|<=2R. Smoothness of T_w and CMH15 imply

    |Delta_w^cov E|<=C |w| e_S
                              a_tau^(-6m-2)R^(6m).

After squaring, integrate the small row using its structural
bound and int_(|w|<=1)|w|^2nu(dw)<infinity. On |y|>R use
the global first derivative bound instead; its contribution
is at most C a_tau^(-2)R^(-p0). For |w|>1, bound the square
by C[|E(y)|^2+|E(y+tau w)|^2]. The outgoing large rate is
bounded, and CMH10--11 bound the incoming measure and its
tail. Apply CMH15 inside the radius R and |E|<=1 outside.

Integrating S and c uses e_S^2<=e_S and CMH8. Thus the
second expression in CMH13 is at most

    C tau_min^(-K)[delta R^(12m)+R^(-p0)].

The first expression is bounded by the same quantity (its
actual local powers are smaller), using the literal source's
moment bound and the first line of CMH15. Set
R=max{2,delta^(-1/(12m+p0))}; enlarging C handles non-small delta.
This proves CMH13. No density of an actual spatial marginal,
uniform uncopied covariance floor, or row derivative is used.

## 6. Source-minus-square transfer with a positive paid error

Fix 0<zeta<1. The current risks differ by CMH4. At the literal
source, changing U to I in the SAME predictor costs at most
2epsilon_B, and changing W_U to W_I costs at most C E_B|E|.
Consequently

    |Scal_U-Scal_I|
       <=kappa[2epsilon+2epsilon_B+C E_(B_c,copy)|E|].    (CMH16)

For the physical squares use
|b-z|^2>=(1-zeta)|b|^2-zeta^(-1)|z|^2 with

    b=(Delta_w^cov W_I)psi(v),
    z=Delta U psi(v)-(Delta_w^cov E)psi(v).

This yields

    Dcal_U>=(1-zeta)Dcal_I
         -(2/zeta)[E_(nu_h)Gamma_Q U
                +E_(nu_h,copy)int Q|(Delta_w^cov E)psi|^2nu].    (CMH17)

Combining CMH16--17 gives a nonnegative error density e(c) such
that

    BOX: Scal_U-Dcal_U
          <=Scal_I-(1-zeta)Dcal_I+e(c),

    int e(c)dc<=C zeta^(-1)h^(-1)tau_min^(-K)delta^theta. (CMH18)

All sources, priors, marks and predictors in this inequality are
the ones explicitly defined above. The bound is uniform in the
native classical index. It is weaker in rate than HBT's scalar
primitive cancellation, but it is an actual all-order matrix
transfer with no raw fresh energy trace.

For a deterministic amplification bounded by G, its error cost
is at most G times the right side. For example set

    h=delta^b,  tau_min=delta^c,  zeta=delta^s,
    b,c,s>0,  b+Kc+s<theta,  b>2c.                    (CMH19)

These inequalities have solutions. The error tends to zero
while the retained fraction 1-zeta tends to one, the horizon
log(1/tau_min)=c log(1/delta) tends to infinity, and h/tau_min^2
tends to zero. A sufficiently slowly growing deterministic G
is compatible as well. This is the same polynomial-floor
principle as PRS, not a proof of an unbounded random A-clock.

### Exact-full-square corollary

The apparent loss of zeta Dcal_I in CMH18 can itself be paid.
NCM's fixed-floor derivative bound, the bounded rotation and
|W_I|<=1 imply, for |w|<=1,

    |Delta_w^cov W_I|
       <=C min{1,(1+tau/a_tau)|w|}.

The actual natural small row is structurally bounded. For L>=1,
splitting the stable integral at radius 1/L gives
int_(|w|<=1)min{1,L^2|w|^2}nu(dw)<=C L^sigma. Since
1+tau/a_tau<=2tau^(-1/sigma), and the COMPLETE natural large
rate is bounded, one obtains

    Dcal_I(tau)<=C/tau.                                  (CMH20)

Along each focal characteristic tau=L-c, therefore,

    int Dcal_I dc<=C[1+log(1/tau_min)].                  (CMH21)

The bound is uniform in the native index and h. Positive averaging
of the original birth record and the fixed characteristic family
only changes the structural constant. Add zeta Dcal_I to the
positive error in CMH18. The result keeps the ENTIRE square:

    BOX: Scal_U-Dcal_U<=Scal_I-Dcal_I+e_full(c),

    int e_full(c)dc
      <=C zeta[1+log(1/tau_min)]
        +C zeta^(-1)h^(-1)tau_min^(-K)delta^theta.        (CMH22)

The schedule CMH19 pays both terms, including zeta=delta^s.
Deterministic bounded amplification is treated exactly as before.
This strengthens only the error bookkeeping; the immutable signed
source-minus-square on the right remains unestimated.

## 7. What remains after the transfer

CMH22 returns exactly the IMMUTABLE current-source obstruction
Scal_I-Dcal_I, now for a bounded matrix risk with the same native
faces. It does not give this expression a favorable sign. The
physical mean Mcal_U and ordinary copy Ccal_U in CMH7 must also
be paid in whatever proposed complete matrix ledger is used.
The true source cannot be refitted or replaced by a terminal prior.

The cancellation of Gamma(U,psi) therefore removes an additional
vector-interface concern; it does not supply the missing native
source chronology. The fixed future SPATIAL reward, two-color
coarse face, and all original NLA hypotheses remain in force.

Source binding: NLA a0b78dd9cf86ae5c47327a3028c7754b878fd8e9;
HVR 39f5d7e13dbbb32466bbae912a7c1c5a05834c14;
BAT26 8d6da52bcd740099d1f77f54789e406553136dbf;
BLC26 v2 9675387c07ba3257a62d1e6d53048a951022ab4a;
NCM26 v1 6f0089762906965e7e1f3752547c47d74484abe1;
TCM26 v1 692bc2ad4ff78ef45445ee8c54dc2b738383fdbf;
HBT26 a5ea5d5688beadd69fbd916179c24752334d5463;
PRS26 f795b041744fb99fed787de03aaf71b4697ff87d.
Their exact scope is retained. No unrestricted target resolution
is claimed by this auxiliary transfer.
