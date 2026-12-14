# Original GRC price splitting and the precise interpolation gate

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **OPI37**.
Status: proved original-source price identity and square bound;
scope analysis of the proposed LSI transfer. No sublinear-R complete
current estimate is obtained in this note.

## 1. Exact original objective and sources read

The root requested testing LSI37's interpolation against the ORIGINAL
GRC/SLC parameter R, rather than identifying that parameter with LSI's
auxiliary upper control box. This note uses the original JCL/NCA/RTO
functional and its own actual SLO optimizer throughout.

Read in full: JCL35 `c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58`,
NCA35 `616db0c2580d130098cb78f1ee33dc29e02be3eb`, NFR35
`458d6c63c06528355ea2416674d9b95c0b6781ea`, their matching audits
recorded in ACK37 `65edddc55ca7611ab0347c268f35e01bee519765`, and
RGC37 `a2f0a7e6c755c3016a639dc9f61ec1aa20dafbeb`.
Also read GRC36 `5482042dcea4c52d92d187dd908da3e384df8b86`,
SLC37 `root_sublinear_penalty_losses_conditional_closure.md`, and
the complete JZF35 source `aa833b1396099952e5c8ad9373f68eaccf208bbf`
with audit `5d31c5c0733693ff78ba95a809db60776cc17268`. RBD37 was
read in full with its expressly non-native scope retained.

Let beta=B/H, ell=exp(-B), u be the genuine common future buffer,
s=exp(-beta u), g_i=exp(-beta f_i), and ghat_i=s g_i. At the actual
old observed decision theta_N define

    X=ghat_0 exp(theta_N), Y=ghat_1 exp(-theta_N),
    hhat=s sqrt(g_0g_1),
    L_0=(sqrt(X)-sqrt(Y))^2=X+Y-2hhat>=0,
    C_0(z)=E_N int K_N(y-z)L_0(z,y)dy.                (O1)

The ORIGINAL signed gauge is F_R=int C_0 dmu-R Ehat, with Ehat
the actual shifted exponential gray charge of RGC. Its raw first
variation and selector are those of this functional, not of LGI.

## 2. Separate the true gray price from the unpenalized gradient

At any source put

    p_gray,i=beta R ghat_i,
    p_0,0=beta E int K_N(X-hhat)dy,
    p_0,1=beta E int K_N(Y-hhat)dy.                   (O2)

Then the exact source derivative price is

    p_R,i=-bbar_i=p_gray,i+p_0,i.                    (O3)

At an active cap i with t=g_i and rho=sqrt(ell/t), this is exactly

    p_R,i=beta s t[R+phibar_i-rho],
    p_0,i=beta s t(phibar_i-rho).                    (O4)

The residual p_0,i may have either sign. It is not the nonnegative
hinge price of LGI/LSI. The full price p_R,i is nonnegative above
the actual JCL gradient-sign threshold.

There is nevertheless a useful exact square bound. Since

    X-hhat=sqrt(X)(sqrt(X)-sqrt(Y)),
    Y-hhat=-sqrt(Y)(sqrt(X)-sqrt(Y)),

weighted Cauchy--Schwarz gives, sourcewise,

    |p_0,0|^2<=beta^2 [E int K_N X dy] C_0(z),
    |p_0,1|^2<=beta^2 [E int K_N Y dy] C_0(z).

Using X,Y<=s exp(B/2),

    |p_0,i|<=C_B H^(-1) sqrt(C_0(z)).                (O5)

Every old decision and covariance correlation remains inside the
two factors before the uniform bound. No monotonicity of a
sourcewise loss in N is needed for this inequality.

In contrast, p_gray,i is bounded below by
beta R s ell. It need not vanish when C_0(z)=0. For example, a
constant single feature vector has an exactly matching old decision
and zero Jensen loss, while p_gray,i remains positive. Therefore
the LSI price-to-squared-loss Cauchy bound cannot be applied to
p_R,i by deleting its gray baseline.

## 3. The source-completed material part already has the right scale

On the ACTUAL source-feasible shifted law,

    A_q fhat_i<=-eta-delta J_i<=0.

The regularizer source contribution is nonnegative:

    sum_i (-p_gray,i) A_q fhat_i
                 >=sum_i p_gray,i(eta+delta J_i).     (O6)

The signed unpenalized source contribution, if separated from it,
has adverse part bounded using O5 and the uniform boundedness of
C_0 by

    C_B H^(-1) sum_i |A_q fhat_i|.                   (O7)

The corresponding calendar measure is genuinely paid. Since
sum_i fhat_i=H+D+2u and every shifted generator is nonpositive,
the finite-stage Dynkin identity gives on a declared horizon

    int int sum_i |A_q fhat_i|dmu dt
       <=E D(0)+2u(0).                              (O8)

The right side is structural on the native own-height/source
ledger. The constant H cancels exactly. Finite variation versions
use the same nonnegative source-completed measures. These are
actual-law estimates, not a weighted posterior action assertion.

O6--O8 do not introduce a new debit into ACK's already nonnegative
FULL source completion. They identify which part could be paid
at H^(-1) if one chooses to split that completion. Thus the
regularizer's adverse material term is not an independent missing
R/H cost after the exact source cancellation.

## 4. What remains after the exact NCA baseline cancellation

On negative active-height curvature d<0, the covariance-AVERAGED
NCA formula of ACK is

    Abar>=p_R,i|d|+s(R-1)S/2+s Dbar_R,
    Dbar_R=sum_l g_l delta_w^2 phibar_l
             -(R-1)^(-1)sum_(l,sign)|Delta_sign phibar_l|^2. (O9)

For a binding negative-curvature comparator, the first term cancels
the ENTIRE p_R,i|d| material price exactly. The remaining positive
feature remainder and selected signed decision quantity in O9
are literal. In particular no second p_gray material debit may
be added after this cancellation.

The leading term sum_l g_l delta^2 phibar_l has no factor beta.
It is a Gaussian decision-transport term, not the height derivative
p_0,i. Its full even frozen-height negative part has the relative
C_0 clock used in RGC; its selected sign and same-prior decision
reserve must still be handled. The square penalty carries 1/(R-1)
and can be compared to a declared remaining decision reserve, but
that does not insert H^(-1) into the leading term.

Consequently O5 alone supplies no second bound on the SAME residual
required to repeat LSI's sourcewise minimum. In LSI the nonnegative
hinge price was itself an old-loss amplitude, and a smaller genuine
comparison box made its squared-loss coefficient source-dependent.
For the present original current, replacing the leading selected
decision term by p_0,i times a paid height action would be a new
mathematical assertion, not a consequence of O5 or O9.

## 5. The original linear R debit is a signed-clock issue

RGC's complete proved inequality is

    F_R'>=remaining_decision_reserve
                      -gamma (F_R+R Ehat)/tau,

with actual source terms retained if desired. PGC gives Ehat<=C/H
times a uniformly bounded height/buffer ledger. The R/H term arises
when the nonnegative unpenalized Jensen loss is written in terms
of the SIGNED gauge. It is not the already-cancelled price in O9.

At a first zero, int C_0 dmu=R Ehat can be nonzero. Replacing it
by zero, replacing R by sqrt(R), or using the LSI square root in
its auxiliary upper box Q would change the current being estimated.
SLC still requires the complete SAME-law error Psi(R)/H and its
stated uniform clock exponents. O5--O9 do not supply that error.

The audited JZF instantaneous calibration is consistent with every
identity above: its raw signed test can vanish along a source fibre
while the complete current is strictly negative for every allowed
row. Its own gray heights scale as H/R, and it lacks the native
bounded-height entrance. RBD additionally supplies an actual
own-zero bounded-budget finite-state history but lacks stable
kinetic geometry, the RTO observer and a native positive coarse
gap. Those diagnostics rule out a purely formal transfer based
only on price splitting, row optimality and the PGC budget. They
do not rule out a new native-history estimate.

## 6. Constructive consequence of the test

The new exact resource is the original residual-gradient estimate
O5 and its honest H^(-1) source measure O7--O8. The remaining
interpolation target must act on the COMPLETE selected decision
residual after O9, or on the original R Ehat clock using retained
native source/decision resources. It must retain the actual raw
optimizer, posterior coefficients, source completion and copy.

No square-root-in-R improvement is claimed from the present
calculation. Its role is to keep the justified original price
split available while preventing a false identification with the
different, proved square-root mechanism of LSI37.
