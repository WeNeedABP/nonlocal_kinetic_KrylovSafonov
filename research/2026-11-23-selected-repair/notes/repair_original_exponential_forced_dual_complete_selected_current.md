# The original exponential gray term forces a dual shift in the complete selected current

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **OFR37**.
Status: proved original-objective sourcewise selected-value estimate
and complete-current allocation; independent audit requested. The
remaining positive-Jensen-clock to signed-gauge conversion is open.

## 1. Exact objective, law and antecedents

Use the ORIGINAL shifted JCL/NCA/RTO functional and its own actual
raw optimizer, not the LGI hinge law. Read JCL35
`c3aaaaf860bce0fd447a14af6e8a5dca8e0a2e58`, NCA35
`616db0c2580d130098cb78f1ee33dc29e02be3eb`, NFR35
`458d6c63c06528355ea2416674d9b95c0b6781ea`, their matching audits
in ACK37 `65edddc55ca7611ab0347c268f35e01bee519765`, and RGC37
`a2f0a7e6c755c3016a639dc9f61ec1aa20dafbeb`. Also use KHG37
`81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8` and OPI37
`214764c78a3e3b6523717a795ac00d60386b1eaf`. The forced-shift
interpretation was independently suggested by the root after its
own complete rereading of JCL/NCA/NLR/QSR.

Fix one classical cap stage, terminal T, positive observation-age
band and controlled annulus E. Choose the fixed reference upper box
Q_0, enlarged upper box Q>Q_0, and relaxed source allowance as in
KHG, with kappa_h>0 and delta=delta_0-2kappa_h>0. The actual full
row is q=a+r1_E, 0<=r<=Q. SLO/RTO constructs its OWN law optimizing
the covariance-AVERAGED raw ORIGINAL R-functional under those
declared source constraints. The physical box is fixed before
H,R and the classical limiting steps; no Q-to-infinity limit is used.

Use RGC's permitted fixed observer intensity c_obs=a/2. Its actual
covariance law and copy retain every variance mark and the true
changed-copy decision. All priors below are independent of the
separately realized future covariance, and all averaging precedes
the row optimization.

Write beta=B/H, ell=exp(-B), s=exp(-beta u), and g_i=exp(-beta f_i),
where u is the genuine common future buffer. Define

    F_0,N=Nhat_N-Uhat>=0,
    F=E_N F_0,N-R Ehat,
    Ehat=(1+ell)-s int(g_0+g_1)dmu.                    (F1)

The symbol F_0 below denotes E_N F_0,N. It is the nonnegative
Jensen gap, not the signed gauge F.

## 2. An exact all-mark gray expansion at an active cap

At a source with active cap i, let j be the inactive cap and put
t=g_i(z), rho_h=sqrt(ell/t), d=delta_w^2 f_i. The source has
g_j=ell, Yf_j=0 and d_j<=0. Define the nonnegative exponential
receiving remainder

    S=sum_(sign=+,-){g_i(z+sign L_t w)-t
                            +beta t[f_i(z+sign L_t w)-f_i(z)]}
                    +delta_w^2 g_j.                 (F2)

Convexity of the exponential and g_j>=ell make S>=0 for EVERY
mark, not only d<0. Its exact identity is

    delta_w^2(g_0+g_1)=-beta t d+S.                   (F3)

Let A_0 be the averaged raw second difference of the shifted
UNpenalized Jensen-gap backprojection, on the same actual prior.
Set

    alpha=R beta s t,
    p_0=beta s t(phibar_i-rho_h),
    p_R=alpha+p_0=-bbar_i>=0.

Here p_0 may have either sign. OPI proves
|p_0|<=C_B H^(-1)sqrt(C_0(z)); directly
|p_0|<=C_B beta s t. The actual raw coefficient has the exact form

    A_R=A_0-alpha d+R s S.                            (F4)

The positive remainder in F4 is literal receiving information.
No feature coefficient or old Gaussian posterior is refitted.

## 3. The ORIGINAL constrained dual and its forced lower shift

With dm=nu/2 on E define

    c=C+eta-delta J_i-Yf_i-a L_1 f_i,
    V_R=max_{0<=r<=Q, int_E r d dm<=c} int_E r A_R dm,
    M_R=p_R c+V_R.                                   (F5)

The strict reference gives

    c>=-Q_0 N_-+s_0,
    N_-=int_(E,d<0)|d|dm,
    s_0=eta+2kappa_h J_i.                             (F6)

Let lambda_R>=0 be an attained raw dual multiplier for V_R and put
rho=lambda_R+alpha>=alpha. Equations F4--F5 give EXACTLY

    M_R=(p_0+rho)c
              +Q int_E[A_0+R s S-rho d]_+dm.         (F7)

The coefficient p_0+rho=p_R+lambda_R is nonnegative. This is the
actual original raw optimizer's dual, with its actual material price
still included. The lower shift alpha comes from the gray term's
raw second difference; it is not an imposed change of objective.

Put B_R=A_0+R s S and e_R=int_(E,d<0)(B_R)_-dm. Restrict F7 to
d<0 and use (B_R+rho|d|)_+>=rho|d|-(B_R)_-. Then F6 implies

    M_R>=K_R-Q e_R,
    K_R=[rho(Q-Q_0)-p_0 Q_0]N_-+(p_0+rho)s_0.         (F8)

Since p_0/alpha=(phibar_i-rho_h)/R<=exp(B/2)/R, a structural
threshold R>=exp(B/2)Q_0/(Q-Q_0), together with the gradient-sign
threshold, ensures K_R>=0. The exact K_R can be retained as an
additional positive sourcewise resource. At a common H plateau
the constant floor is feasible and M_R>=0 directly; no active-index
division is needed there.

## 4. Bound the remaining raw negative part with all allocations visible

Apply the covariance-AVERAGED NCA identity in ACK on d<0. Subtract
alpha|d| from its exact full linear credit. One obtains

    B_R>=p_0|d|+s(R-1)S/2+s Dbar_R,
    Dbar_R=sum_l g_l delta_w^2 phibar_l
             -(R-1)^(-1)sum_(l,sign)|Delta_sign phibar_l|^2.

Consequently

    e_R<= (p_0)_- N_-+E_lead(z)+(R-1)^(-1)E_sq(z),   (F9)

where

    E_lead(z)=int_(E,d<0)[s sum_l g_l delta_w^2 phibar_l]_-dm,
    E_sq(z)=s int_E sum_(l,sign)|Delta_sign phibar_l|^2dm.

The positive s(R-1)S/2 was dropped only here. Retaining it may help
a sharper native comparison, but it is not then a second resource.

### 4.1 The leading term is a relative POSITIVE-Jensen clock

At a fixed covariance and source, freeze the source feature vector
and use the actual nonnegative loss

    L_0(z,theta)=[sqrt(ghat_0)e^(theta/2)
                            -sqrt(ghat_1)e^(-theta/2)]^2.

The leading term is the Gaussian paired kernel increment applied
to this loss; its source-only baseline has zero Gaussian increment.
The exact even Gaussian ratio gives, at each mark,

    K(e-L_t w)+K(e+L_t w)>=2e^(-kappa_N^2|w|^2/2)K(e).

It follows, before any average is moved past a negative part, that

    E_lead(z)<=C E_N[kappa_N^sigma C_0,N(z)].          (F10)

The full stable integral is finite for 0<sigma<2. The true global
Jensen gap is increasing in the future Poisson covariance, whereas
kappa_N^sigma is decreasing. The same RFC/CFC association as RGC
therefore proves

    int E_lead(z)dmu<=(C/tau)F_0, tau=T-t.            (F11)

This estimate has no H^(-1) factor. Its clock is F_0>=0.

### 4.2 Backprojection squares use a declared decision reserve

Jensen first in N, then in the source Gaussian, gives

    |Delta_w phibar_l(z)|^2
       <=E_N int K_N(y-z)
              |exp(s_l theta_N(y+L_t w))-exp(s_l theta_N(y))|^2dy.

The exponential on [-B/2,B/2] is Lipschitz with constant exp(B/2).
If p_N=K_N*mu, the shifted arrays obey
sqrt(a_0 a_1)>=s ell p_N. The exact same-prior decision current

    P_N=int nu(dw)int 2sqrt(a_0a_1)
              [cosh(theta_N(y+L_t w)-theta_N(y))-1]dy

therefore dominates s ell times the corresponding squared decision
increment. Pairing both mark signs and summing the two features
gives the full-mark bound

    int E_sq(z)dmu<=C_B E_N P_N.                     (F12)

No posterior likelihood ratio, extra physical history or unweighted
height budget is used for F12. This allocation spends a factor
C_B Q/(R-1) of the SAME-prior decision reserve in the complete current.

### 4.3 The residual height gradient is a paid H^(-1) term

Since N_-<=J_i and |p_0|<=C_B beta s,

    Q int(p_0)_-N_-dmu<=C_B Q beta s int J_i dmu.      (F13)

PGC gives the uniform calendar mass for int(J_0+J_1)dmu dt on
the actual source-feasible law. Thus F13 is an R-independent
H^(-1) paid-action debit at fixed Q. Alternatively, for sufficiently
large R it can be absorbed by a fixed fraction of the favorable
active source p_R delta J_i, because

    p_R>=beta s ell(R-1).

The common factor s must be retained when making this absorption;
no constant is allowed to deteriorate with the future buffer.

## 5. Complete current and the literal copy

ACK's exact source completion and NFR's full constant floor give

    F'>=a kappa_R E P_N-E Copy_t Nhat
             +int[p_R(eta+delta J_i)
                    +p_R,j(C+2eta+aJ_j)+M_R]dmu.    (F14)

On common H plateaus use their nonnegative source contribution
and M_R>=0. Here J_j=-L_1 f_j at its source maximum. Every
receiving tail and the actual shifted original material source are
included. The literal RTO copy is bounded by (a/2)E P_N at the
chosen fixed observer intensity; its changed decision is included
exactly once by the NFR/RTO trial identity.

Take R above fixed structural thresholds so that
kappa_R>=3/4 and C_B Q/(R-1)<=a/8. Inserting F8--F13 in F14 gives

    F'>=(a/8)E P_N+int[S_R+K_R]dmu
                   -(C Q/tau)F_0
                   -C_B Q beta s int J_i dmu,        (F15)

where S_R=p_R(eta+delta J_i)+p_R,j(C+2eta+aJ_j) is the favorable
actual source expression. K_R is retained only where the active
dual calculation was used; elsewhere its contribution is set to zero.

If R also exceeds 1+C_B Q/(delta ell) with a sufficiently large
fixed constant, the last debit is absorbed by, for example, half
the active p_R delta J_i part of S_R. Thus the selected-value
calculation has a complete R-independent relative clock F_0 and
a structural remaining decision reserve, with no separate adverse
R/H material price.

All statements first hold on a finite controlled annulus and a
positive-age classical band. The negative full-mark majorants and
nonnegative reserve exhaustions are exactly those declared above.
No unresolved singular-age law limit is hidden in this estimate.

## 6. What this strengthens, and what it does not

RGC already proved a complete inequality with an R-independent
POSITIVE-Jensen clock for every feasible row. The additional content
here is the exact original-objective sourcewise forced dual F7,
the nonnegative selected-value resource K_R in F8, and the explicit
separation of residual-gradient, backprojection-square and copy
allocations in F9--F15. It is not a new regularity regime and not
an improvement of the final signed clock by itself.

In particular

    F_0=F+R Ehat.

Substituting this identity in F15 still leaves
-(C Q R/tau)Ehat. PGC only gives Ehat<=C/H times the native
height/buffer ledger. The resulting R/H history loss has NOT
become sqrt(R)/H. It is the conversion from the positive Jensen
gap to the signed gray gauge, not the material price that has
already canceled in the exact selected repair.

The original GRC/SLC closing problem therefore remains the native
payment of that gray clock using S_R, K_R, the remaining decision
reserve and actual history, or a genuinely sharper complete current.
The R-independent H^(-1) term in F13 is already paid/absorbable and
must not be mistaken for a solution of the whole gray-clock gate.
