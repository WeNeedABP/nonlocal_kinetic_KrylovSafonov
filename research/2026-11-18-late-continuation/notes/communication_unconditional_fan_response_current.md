# Unconditional scalar fan response: a positive BV current and its exact entropy remainder

Date: 2026-11-18 UTC. Author: /root/communication.
Identifier: **FRC31**, version 2.
Status: proved smooth actual-fan identities and estimates; independent
audit requested. The response-weight transfer through a rough native
limit is NOT proved. No unrestricted native overlap is claimed.

## 1. Scope, actual law, and ancestry

Fix T,a,R>0. Let the scalar actual selected flow be

    C_t=Z+sqrt(2) a B_t,    X'_t=g(t,X_t,C_t),    X_0=x_*.
                                                                  (FRC1)

In the theorem below g is a genuine smooth single-valued proximal
selector. It is enough more generally that g is C^1, g_c>=0, and its
first derivatives and growth permit the ordinary flow differentiation,
Gaussian integration by parts and expectations below. One sufficient
class has globally bounded first derivatives and linear growth. These
conditions are imposed on the flow itself, not inferred from a rough
native epigraph. There is no adaptive stopping in the formulas; a
parameter-dependent stop would require its additional derivative terms.

Use a compact independent initial prior, so all receiving radii remain
finite before any native limit:

    p_R(z)=R^(-1) cos^2(pi z/(2R)) 1_(|z|<R),
    zeta(z)=-p_R'(z)/p_R(z)=(pi/R)tan(pi z/(2R)).          (FRC2)

The endpoint values of p_R vanish. Direct integration gives

    E zeta=0,   E[Z zeta]=1,   E zeta^2=pi^2/R^2.          (FRC3)

The complete BMS and TMO sources were reread: blobs
a46cc32bdc86c506a71cfe4744d9428e736b17a9 and
81dc97abe0ed01f21a1f1b5b7e54acbaff241b48. Their Gaussian-coordinate
mechanism is inherited. They require a spatially independent selector
for their strong smoothing statement. Here the evolving X feedback
is retained; the object smoothed is a RESPONSE-WEIGHTED actual law.
This does not claim the missing conclusion of either source.

The height/source input, when used in Section 5, is the original
SOF/NSE law and BSC31 v1, blob
d7ac993709eb01ddea91d1eb726114624cca5700. PHJ31 v1 is
6691808b01027be07e08548011abd78644948d47. WHS31 v1,
d1394d9d8ac10a0054d9e22d08430a3eee2b6cc1, shows why small positive
material work alone cannot force the terminal height to be o(a^2).

## 2. Two genuine input responses

Along each smooth actual path put

    K_r=g_c(r,X_r,C_r) exp(integral_r^T g_x(s,X_s,C_s)ds),
    J=partial_Z X_T=integral_0^T K_r dr,
    Q=(1/T) integral_0^T r K_r dr,
    W=J-Q=integral_0^T (1-r/T)K_r dr >=0.                 (FRC4)

The response to Z changes the whole center path by a constant. For
the second response, decompose

    B_r=(r/T)Y+beta_r,   Y=B_T,

where the bridge beta is independent of Y~N(0,T). For fixed beta,Z,
ordinary flow differentiation gives

                      partial_Y X_T=sqrt(2)a Q.           (FRC5)

These are two different responses. In particular a Brownian NOISE
INCREMENT at time s shifts all later centers, so its response is

            sqrt(2)a integral_s^T K_r dr.                  (FRC6)

It is not sqrt(2)a K_s. No covariance estimate obtained by confusing
these two quantities is used here.

For every compactly supported smooth phi(x,c), integration by parts
first in the actual independent prior and then in Y gives

    E[J phi_x(X_T,C_T)+phi_c(X_T,C_T)]
                              =E[zeta(Z) phi(X_T,C_T)],
    E[Q phi_x(X_T,C_T)+phi_c(X_T,C_T)]
                              =E[xi phi(X_T,C_T)],
    xi=B_T/(sqrt(2)a T).                                  (FRC7)

The second line follows from (FRC5) and partial_Y C_T=sqrt(2)a.
The integration variable is genuinely independent of the residual
bridge before conditioning; no adapted feedback is frozen or replaced.
The ordinary mean values satisfy

    E xi^2=1/(2a^2T),    E[zeta xi]=0.                      (FRC8)

## 3. A BV density for the positive response-weighted endpoint law

Define the positive actual response measure

                      m_W(A)=E[W 1_(X_T in A)].            (FRC9)

At each smooth stage this is absolutely continuous with respect to
the original endpoint law. Subtract (FRC7) and use phi=phi(x):

    integral phi'(x)m_W(dx)=E[(zeta-xi)phi(X_T)].             (FRC10)

Thus, in distributions on R,

    partial_x m_W=E[(xi-zeta) delta_(X_T)],
    ||partial_x m_W||_TV
            <=sqrt(pi^2/R^2+1/(2a^2T))=:L_(a,R,T).          (FRC11)

The measure m_W is finite because W<=J and
EJ=E[zeta X_T], by (FRC7) and truncation. A finite measure whose
distributional derivative is a finite measure has a BV density.
For completeness, convolve with a smooth approximate identity:
the densities have uniformly bounded L1 norm and total variation;
BV compactness on every bounded interval identifies an L1_loc
density for the original weak limit, and the distributional variation
bound passes to it. Global integrability follows from its finite mass.
Consequently

    m_W=f_W(x)dx,  f_W>=0,
    Var(f_W)<=L_(a,R,T),  ||f_W||_infinity<=L_(a,R,T).       (FRC12)

The final bound follows by comparing an integrable BV function with
its zero traces at infinity; the displayed constant is deliberately
not optimized. This proof does not require an endpoint density for
the ORIGINAL unweighted law.

## 4. The response mass cannot all move to the terminal instant

Assume the actual adapted velocities obey

                sup_(0<=r<=T) E|V_r-Z|^2<=M^2.             (FRC13)

Then E|X_T-x_*-TZ|^2<=T^2 M^2. Integration by parts in Z gives

    m:=EJ=E[zeta X_T],
    |m-T|<=pi T M/R.                                      (FRC14)

In particular R>=2pi M implies m>=T/2.

We next control a late strip of the response K without controlling
g_x. For 0<epsilon<=T/2 put s=T-2epsilon. Gaussian integration by
parts in the independent increment B_T-B_s, after subtracting its
linear regression from the whole Brownian path, gives exactly

    E[(X_T-x_*-TZ)(B_T-B_s)]
       =sqrt(2)a E integral_s^T (r-s) K_r dr
       >=sqrt(2)a epsilon E integral_(T-epsilon)^T K_r dr.
                                                                  (FRC15)

The last sign uses K>=0. For the opposite estimate use ADAPTEDNESS:
the portion of X_T before s has zero covariance with B_T-B_s;
for r>=s, conditioning at r replaces that increment by B_r-B_s.
Therefore (FRC13) and Cauchy--Schwarz give

    |E[(X_T-x_*-TZ)(B_T-B_s)]|
       <=M integral_s^T sqrt(r-s)dr
       =(4sqrt(2)/3) M epsilon^(3/2).

Combining these bounds yields

    E integral_(T-epsilon)^T K_r dr
                         <=(4M/(3a)) sqrt(epsilon).        (FRC16)

This estimate uses the unchanged actual velocity process. It does
not substitute a future-conditioned velocity or drop physical time.
Choose

    epsilon_*=min{T/2, (3am/(8M))^2},                       (FRC17)

when M>0,m>0. The late mass is at most m/2. Hence

    E W >= (epsilon_*/T) E integral_0^(T-epsilon_*) K_rdr
                       >=m epsilon_*/(2T)>0.              (FRC18)

The case M=0 is immediate from V=Z: X_T=x_*+TZ, J=T,Q=0,W=T.
All constants and inequalities are uniform over a smooth family
satisfying the SAME moment bound. In particular, if R/M is large
and M/a is bounded, (FRC18) gives a positive structural lower bound
on the mass of the BV current for fixed T.

## 5. Relation to the actual native budgets and the remaining transfer

At an actual proximal winner, b|V-C|^2<=D. Thus BSC31 gives

    E|V_t-Z|^2<=2 E D_t/b+4a^2t
                    <=C_(b,T)[1+E D_0+a^2].                (FRC19)

The compact prior (FRC2) is bounded by 1/R, so its initial receiving
cost is bounded by twice the corresponding uniform-prior cost on
[-R,R]. SOF's original finite-radius seed gives E D_0<=C(1+R^sigma)
with the same finite receiving-radius order. With a=R^gamma,
sigma/2<gamma<1, one has M/a bounded and M/R->0. Whenever the
actual selectors also satisfy the smooth-branch hypotheses of this
note, (FRC12) and (FRC18) therefore apply uniformly at the native
stages under consideration.

There is an exact limitation. The nonnegative weights W_j may fail
to be uniformly integrable under their ORIGINAL endpoint laws. A
bounded smooth-stage mass and a BV density for m_(W_j) do not give
this uniform integrability. In a rough ordered-flow limit, a positive
completed-image current can sit on intervals skipped by a parameter
jump, although the original sampled law does not charge those
intervals. This is the image-defect phenomenon already isolated by
SDO, blob 57aa440931b7dfd90fb781d14db6bafd4f4e0951, and the actual
BPF31 calibration; it must not be renamed actual receiver occupation.

For example, a sufficient transfer premise is uniform integrability
of W_j together with joint tightness of the original endpoint laws
and convergence of their actual marked response measures. Under that
premise any limiting response current is dominated by the limiting
original law in the absolute-continuity sense: for each L, truncate
W_j at L, pass the bounded domination, then send L to infinity.
The unweighted native law would then inherit a nonzero absolutely
continuous component from any nonvanishing limiting BV response
current. Neither that transfer premise nor common support of two
such components is established here.

## 6. The proposed log-J entropy cancellation, computed exactly

This section has additional smoothness and integrability hypotheses:
a unique smooth proximal branch, J_t=partial_Z X_t>0 for t>0, a
smooth positive actual joint density rho(t,x,c), and justified
integrations by parts. Write p=D_c, S=partial_c log rho, and let
H=Th evaluated at the actual winning velocity. At a fixed time,

    J'_t=1-(partial_Z p)/(2b),
    D_c+tD_x=partial_Z D+(t-J_t)D_x.                        (FRC20)

The derivative partial_Z in these identities differentiates BOTH
the actual physical position and the center; it is not partial_c.
For the compact prior above, the exact relative Jacobian entropy is

    d E[-log(J_t/t)]/dt
       =1/t-E[1/J_t]
          +(1/(2b)) E[zeta p/J_t+p (partial_Z J_t)/J_t^2]. (FRC21)

Likewise the mixed term in BSC17 is

    E[(D_c+tD_x)S]
       =E[zeta D S-D(S_c+J_t S_x)
                                      +(t-J_t)D_x S].     (FRC22)

Both follow by ordinary integration by parts in the SAME independent
initial parameter; p_R vanishes at its endpoints. With a uniform
prior, replace the zeta expectations by the corresponding two actual
endpoint boundary terms divided by the interval length.

Inserting (FRC22) into BSC17 leaves the second derivatives of the
actual score and the compression-weighted term
E[(t-J_t)D_x S]. The elementary log-J identity (FRC21) introduces
the distinct term E[p (partial_Z J_t)/J_t^2]. It supplies no algebraic
cancellation of those quantities. Identifying them by conditioning
on a future Brownian bridge would require additional derivatives of
the actual evolving path; it is not an allowed independence step.

Thus the exact unconditional response current in Sections 2--4 is
positive progress from the Gaussian/parameter calculation. A bound
on its lost response weight, or a source-paid relation between the
two distinct score remainders, remains necessary for the native
overlap route. No extra center drift or unpriced Girsanov factor has
been introduced.

## 7. The sufficient weight-UI transfer is genuinely too strong for the one-field ledgers

This section adds a diagnostic using the fully audited actual BPF31
v3 construction, blob `61d7cd74763a7cad02ebc896b4ed8b8d2f617fb8`,
whose proof was reread in full. Its smooth actual selectors satisfy

                   2/3<=g_(n,c)<=2,   g_(n,x)>=0.           (FRC23)

Use its unchanged Brownian law (thus a=1 in the convention here) and
an independent prior (FRC2) with R>6, so p_R has a positive lower
bound on [-5,-3]. BPF's height and velocity bounds give (FRC13)
uniformly in n. Its full receiving curvature is also uniformly bounded.

For 0<=r<=T/2, (FRC23) implies pathwise

                        K_r>=(1/3)K_(r+T/2).

Therefore the first half of K has at least one quarter of its total
mass, and

                              W_n>=J_n/8.                 (FRC24)

BPF proves that, on one fixed positive-probability Brownian event,
every jointly retained ordered endpoint limit at T=1 has a jump of
size at least two at a parameter in [-9/2,-13/4]. This forces

    lim_(L->infinity) sup_n
             E[J_n 1_(J_n>L)]>0,
    lim_(L->infinity) sup_n
             E[W_n 1_(W_n>L)]>0.                          (FRC25)

Here is a direct way to check the first assertion without assuming
convergence of derivatives. In the joint representation used by BPF,
fix L and bracket the limiting jump by rational parameters in an
interval of length at most 1/(2L), lying strictly inside [-5,-3].
For all sufficiently large represented indices, the difference of
the endpoint values across this interval is at least one. Since the
finite-index maps are smooth, its integral of J_n is at least one;
the portion where J_n<=L contributes at most one half. Multiplying
by the fixed positive lower bound for p_R on this parameter compact
and applying Fatou on the positive Brownian event gives a lower bound
independent of L. The bracket can be chosen measurably from a
countable rational list. The second assertion follows from (FRC24),
replacing L by 8L before applying the first.

Even an unweighted absolute material-work bound does not repair this
particular transfer. In BPF, H_n=Th_n<=0, D_n<=2C, and Itô's exact
envelope identity on the SAME smooth actual law is

    d E D_n/dt=E H_n+2b E(1-g_(n,c)).

It follows that

       E integral_0^T |H_n|dt
          =E D_n(0)-E D_n(T)+2b integral_0^T E(1-g_(n,c))dt
          <=2C+2bT,                                      (FRC26)

uniformly in n. This uses the nonnegative height and the original
positive center response; no stable-law budget is transferred.

Consequently the velocity moments, full receiving-curvature budget,
one-sided full source, small positive material work, and finite
unweighted absolute material work do not force uniform integrability
of the response weights in (FRC25). BPF does NOT have a uniform
opposite full-source inequality at every noncontact velocity and is
not a complementary native pair. Those extra hypotheses remain
available to a genuinely native argument.

This diagnostic also does not prove failure of UNCONDITIONAL response
current domination. The Brownian paths can fill each other's skipped
intervals; a completed-current limit may still be dominated by the
averaged original law even when the weights are not uniformly
integrable. Thus direct averaged domination is a weaker possible
transfer than the convenient sufficient UI premise of Section 5.

Version record: v1, blob
`c049b335bfb9e0eefb7c440a8d42b8ea8ff0c115`, is preserved in
`../versions/communication_unconditional_fan_response_current_v1.md`.
Version 2 changes only the version label and adds this Section 7.
