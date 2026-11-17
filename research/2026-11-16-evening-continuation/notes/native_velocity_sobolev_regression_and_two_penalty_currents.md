# Velocity Sobolev regression: two exact penalty currents and the unresolved gate

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: **VSR26**, version 3.
Status: complete scoped auxiliary calculation; independent audit requested.
The unrestricted communication problem remains OPEN.

This records a concrete attempted extension of the finite regression in
RGR/NRT. A fixed reference velocity norm gives a valid, uniformly
coercive risk and a paid complete physical collision current, but its
transport retains both a macroscopic current and a derivative of the
actual output moment. Weighting a velocity derivative penalty by the
actual phase law cancels that principal transport algebraically, but
introduces an uncontrolled hidden-row covariance and coefficient
commutator in the physical current and has no unconditional scalar-risk coercivity. These are
statements about the two explicit penalties below, not an exclusion
of all Hilbert-space or hypocoercive methods.

## 1. Unchanged native law and observation

Keep the SAME ordinary conservative natural law from NLA, its fixed
original birth fiber, immutable bit I, and the same pre-reward harmonic
field 0<=U<=1. Thus

    Q(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v),
    g(v)=c<v>^(-d-sigma),   0<sigma<2,
    lambda<=q<=Lambda,      q(v,w)=q(v,-w),
    (partial_t+V dot grad_X+L_Q)U=0.                    (VSR1)

The canonical natural drift, all small compensated marks, and all
large receiving tails are retained. The actual constant eta reset
is already inside L_Q and is not added again.

Fix epsilon>0 and observe Y=X+epsilon Z with NRT's positive Student
spatial kernel. Its output density is m(y), its current conditional
expectation is E_y, and vbar(y)=E_y V. Write u=E_y U and

    r_X=int m Var_y(U)dy.

Every conditional quantity below belongs to this ONE prior. The
physical scale epsilon is held fixed while differentiating. NLA
supplies the first actual velocity moment needed in Sections 2--5.
An output-space localization can be removed by that moment and the
relative first Student score. No Eulerian time regularity of the
native classifier is being assumed.

## 2. A fixed reference Sobolev norm: a legitimate potential

Fix a finite velocity radius R>=1 and an integer k>d/2+2. Let

    H=H_0^k(B_R),     ||f||_H^2=sum_(|gamma|<=k)
                                    int |D_v^gamma f|^2 dv,       (VSR2)

using zero extension to all velocities. This extension is C_b^2 by
Sobolev embedding. Its norm controls both the supremum and the first
two velocity derivatives. Actual velocities and physical receiving
marks are NOT truncated at R; only the nonconstant predictor feature
f has compact support. The scalar intercept a is free.

For theta>0 define the current variational risk

    P_theta=inf_(a,f)
       E[(U-a(Y)-f(Y,V))^2]
             +theta int m(y)||f(y,.)||_H^2dy.            (VSR3)

At each output y this is a coercive quadratic minimization on
R times H. Eliminating a gives a=u-E_y f; the remaining bounded
covariance form plus theta times the H inner product gives a unique
f by the Hilbert-space normal equation. Set F=a+f and e=U-F.

The exact normal equations are

    E_y e=0,
    E_y[e h(V)]=theta <f,h>_H,   h in H.                (VSR4)

Let C_emb satisfy ||f||_infinity<=C_emb||f||_H. Conditional triangle
inequality gives

    sqrt(Var_y U)
       <=sqrt(E_y e^2)+C_emb||f||_H.

Minimizing the corresponding two nonnegative terms proves

    [theta/(theta+C_emb^2)]r_X <=P_theta<=r_X.           (VSR5)

The upper bound uses f=0, a=u. The constant is uniform in epsilon,
the output density, and the conditional velocity law. It is not
obtained from a conditional Sobolev or pressure bound.

At a genuine eta product birth, I is independent of V conditional on
the noisy raw X. For the target I, the optimizer is f=0, a=E_y I.
Hence P_theta(I)=r_X(I) exactly. For two same-prior targets U,G,
quadratic minimization gives

    |sqrt(P_theta(U))-sqrt(P_theta(G))|
                                      <=||U-G||_(L2(prior)).     (VSR6)

Thus the usual actual product-birth coarse face and native fine face
transfer, with their unchanged errors and timing. Neither a new
birth law nor a spatial plateau is introduced.

For fixed positive theta, epsilon, the Student relative scores and
the Hilbert normal equation give spatial derivatives of a and f
with finite bounds depending only on these fixed parameters and
the displayed norm. In particular the formulas below are legal by
the ordinary optimizer envelope, approximation in H, and localization.
No uniform bound as epsilon or theta decreases is asserted.

## 3. Complete collision: paid without differentiating q

On a physical velocity jump Y is unchanged. The full harmonic product
rule and the optimizer envelope give the COMPLETE reverse collision

    C_theta=2E[e L_Q f(Y,V)]-E Gamma_Q(U-f(Y,V)).         (VSR7)

There is no physical contribution from the base density m in the
reference penalty, since a velocity jump leaves raw noisy X fixed.

The natural-row estimates used in RGR/BCV give

    |L_Q f(v)|<=C ||f||_H                               (VSR8)

uniformly in the physical sender. To verify this, pair the ORIGINAL
even q on small marks; the second difference of f contributes
C||D_v^2 f||_infinity |w|^2, and the ground correction contributes
C||D_v f||_infinity |w|^2. The complete natural large-jump activity
is uniformly bounded, so all receiving tails contribute at most
C||f||_infinity. This is not a globally even or bounded-Q shortcut.

Conditional and output Cauchy--Schwarz therefore imply

    C_theta<=C theta^(-1/2)P_theta
                        -E Gamma_Q(U-f(Y,V)).          (VSR9)

Indeed 2||e||_(L2) ||f||_(L2(m;H))
<=theta^(-1/2)[E e^2+theta int m||f||_H^2].
The complete nonnegative physical square remains. The constant in
VSR9 has no epsilon dependence and no derivative norm of q.

This valid collision estimate is the useful part of the reference
penalty. It does not pay the transport derived next.

## 4. Exact reference-penalty transport

Let d_e(y)=E_y[e V]. The base output mass obeys
partial_t m+div_y(m vbar)=0 under transport. At the current optimizer,

    T_theta
       =2E[e V dot grad_y F]
             -theta int m vbar dot grad_y ||f||_H^2

       =2 int m d_e dot grad_y a
          +2theta int m sum_j
                 <f,(v_j-vbar_j)partial_(y_j)f>_H.      (VSR10)

The second equality applies VSR4 only to
v_j partial_(y_j)f, which belongs to H because the feature support
is fixed. It does NOT apply that equation to the unbounded affine
function v_j partial_(y_j)a. The first macroscopic current therefore
remains explicitly.

Expanding the integer Sobolev norm gives the more diagnostic identity

    T_theta
      =2 int m d_e dot grad_y a

       -theta sum_(j,gamma) int_(y,v)
          [(v_j-vbar_j)partial_(y_j)m
                           -m partial_(y_j)vbar_j]
                              |D_v^gamma f|^2

       +2theta sum_(j,gamma) gamma_j int_(y,v)
             m D_v^gamma f
                      partial_(y_j)D_v^(gamma-e_j)f.   (VSR11)

The last sum omits terms with gamma_j=0. Formula VSR11 follows from

    D_v^gamma[(v_j-vbar_j)partial_(y_j)f]
      =(v_j-vbar_j)partial_(y_j)D_v^gamma f
                      +gamma_j partial_(y_j)D_v^(gamma-e_j)f

and one integration by parts in y. All velocity integrals in VSR11
are the REFERENCE Lebesgue integrals in VSR2. They cannot be replaced
by conditional actual velocity averages.

Consequently the exact full ordinary identity is

    -dP_theta/dt=T_theta+C_theta.                       (VSR12)

The reference norm has neither removed the macroscopic d_e current
nor the derivative of m(v-vbar). Estimating those scores separately
costs epsilon^(-1). Native ordinary work and near-bit fidelity do
not currently supply a uniform bound for these terms. This is the
same kind of current-moment issue isolated in NRT, rather than a
new transport estimate.

Including affine velocity features separately can alter the first
term of VSR10; it must then retain their actual covariance-penalty
derivatives and pressure fluxes, as in BCV/NVR. VSR10 does not claim
to cancel those by density of a bounded feature family.

## 5. Weighting the derivative penalty by the actual phase law

Consider instead the different formal variational value

    P_act=inf_F E[(U-F(Y,V))^2
                                +theta |grad_v F(Y,V)|^2].       (VSR13)

The penalty in VSR13 is integrated under the actual joint posterior,
not under the reference measure of VSR2. The following identities
are conditional on a smooth stationary optimizer F and admissibility
of the displayed variation directions. No existence, density, or
uniform coercivity theorem for VSR13 is asserted.

For definiteness, the transport variation
h=V dot grad_y F is legitimate when the corresponding second moments
and all displayed integrals are finite. The BCV moment regime
d+2sigma>2 supplies the actual second moment, but is not the full
target range. At the fixed smooth stage one may use cutoffs and
pass only when their fluxes are paid. The normal equation is

    E[(U-F)h]=theta E[grad_v F dot grad_v h].            (VSR14)

The exact reverse transport is

    T_act=2E[(U-F)V dot grad_y F]
                       -theta E[V dot grad_y |grad_v F|^2].

Using h=V dot grad_y F in VSR14, including its derivative of V,
cancels the principal transport and yields

    T_act=2theta E[grad_v F dot grad_y F].              (VSR15)

This algebra is real, but the mixed gradient in VSR15 has not been
paid. More importantly, the physical current of THIS penalty is

    C_act=2E[(U-F)L_Q F]-E Gamma_Q(U-F)
                              -theta E L_Q|grad_v F|^2.         (VSR16)

There is a further observation-prior issue before using the normal
equation on this collision term. In general L_Q F depends on the
HIDDEN actual X as well as on (Y,V); it is not an admissible predictor
variation. Smoothness of the original row alone does not fix that.

To state the diagnostic reduction precisely, let

    bar_L_y F(v)=E[L_Q F(Y,V) | Y=y,V=v],
    C_F(y,v)=Cov(U,L_Q F | Y=y,V=v).                    (VSR17a)

The first expression is the conditional actual operator on functions
of v, with its conditional drift and row bar_Q. Such a row is only
defined almost everywhere under the actual conditional phase law.
Assume ADDITIONALLY that it has a sufficiently smooth extension and
that h(y,v)=bar_L_y F(v) is an admissible variation. Neither condition
is a native consequence.

The exact decomposition is

    E[(U-F)L_Q F]
       =E[(U-F)bar_L_Y F]+E C_F.

Using VSR14 on the first term, and the conditional physical product
rule on the penalty, gives

    C_act=-E Gamma_Q(U-F)-theta E Gamma_(bar_Q)(grad_v F)
          +2theta E[grad_v F dot [grad_v,bar_L_Y]F]
          +2E C_F.                                    (VSR17)

The last term is the same-prior covariance of the live field with
the hidden coefficient action. It is not zero merely because the
ordinary actual U is harmonic or close to its immutable bit.

For a smooth conditional canonical operator the remaining commutator
has the exact formula

    [partial_(v_i),bar_L_y]F
       =(partial_(v_i)bar_b^g_y) dot grad_v F
         +int [F(v+w)-F(v)-1_(|w|<=1)w dot grad_v F]
                         partial_(v_i)bar_Q_y(v,w)nu(dw).       (VSR18)

Both its derivative and the conditional covariance in VSR17 remain
unpaid. Even an individually smooth original row need not give a
smooth conditional row under a possibly singular actual posterior.
If the actual operator happens to be determined by (Y,V), then
C_F=0 and bar_L is that operator. In that special case VSR17 reduces
to the familiar coefficient commutator, which still contains
uncontrolled derivatives of the original q as well as known ground
derivatives. It is not a uniform native bound.

With only the actual hypotheses, VSR16 is the valid unreduced current.
Equations VSR17--18 are conditional diagnostic identities and do not
license inventing a distributional product against a singular law.

The fixed-reference estimate VSR8 cannot be imported into VSR16:
the actual weighted derivative norm in VSR13 does not control
global first/second derivatives or receiving values of F. Even its
scalar-risk coercivity is absent under mere moment assumptions.
For a snapshot with V=+1,-1 equally likely and U=1,0 respectively,
a smooth F flat near those two velocities can have the exact values
1,0 and zero derivative on both support points. Then P_act=0 while
Var(U)=1/4. This is solely an algebraic snapshot showing why an
additional conditional hypothesis would be necessary; it is NOT
an actual native-law or full-row counterexample.

Thus VSR15 cannot be combined with VSR9: they belong to different
penalties and different physical ledgers.

## 6. Literal recent source and boundary bookkeeping

On the original ordinary population there is no artificial recent
source. Its true eta reset remains inside the collision current
exactly once. On a seeded recent population nu_h, retain the same
actual old-parent source B and the same live U.

For the reference penalty, define the fixed-predictor source loss

    L_B(a,f)=E_B[(U-a(Y)-f(Y,V))^2
                                       +theta ||f(Y,.)||_H^2].

For the actual penalty replace the second term by
theta |grad_v F(Y,V)|^2. At a current optimizer F_nu the exact reverse
renewal contribution, whenever the value is defined, is

    S=h^(-1)[P_nu-L_B(F_nu)]
     =h^(-1)[P_nu-P_B-Gap_B],
    Gap_B=L_B(F_nu)-P_B>=0.                            (VSR19)

The current predictor is evaluated under the LITERAL incoming prior.
For the reference penalty its mass weight becomes the source output
density m_B in L_B; the current m is not frozen into a new prior.
The unsigned difference P_nu-P_B remains. Initial seed and terminal
losses are those of the same variational functional under their
actual endpoint laws. Forgetting the original birth fiber, changing
the noise width, or changing theta would require their separate
ledger terms and is not done here.

Neither penalty gives a favorable new source sign. Formula VSR19
also prevents using a self-reset statement for an arbitrary recent
old-parent source.

## 7. Compact parked reachability check

SXC pays a physical-time-integrated near-extreme fresh crossing trace
at compact senders, with all receiving tails and its explicit rejected-
birth sink. It does not change the following elementary sharp-profile
arithmetic. If an actual two-color coupling reaches phase separation
r<1 with probability p(r), the coefficient-one alpha modulus charges
at most a deficit of order alpha log(1/r) on that event. Using only
an unspecified structural O(alpha) native defect bound, the usual
arbitrarily-large-gain argument would require an unbounded
p(r)log(1/r). A bounded gain could suffice if its exact constant
exceeded a separately known defect constant; this observation does
not exclude that possibility. The existing polynomial lower-ball
bound alone does not supply an unbounded gain. This is a restatement
of the inherited logarithmic-separation issue, not a new exclusion
of coupled full-row communication.

## 8. Sources and exact scope

- RGR26 v1, 46e047b40da47b982f42af832f53b7aa57bff0ad:
  current variational regression, complete harmonic square,
  output-mass penalty derivative and native face conventions.
- NRT26 v2, d99aef6957edf3636b80bf65816502af35d1a196:
  exact common-moment transport commutator and same-prior errors.
- BCV26 v2, 8be4e3e3899e49b9e9d41c6d86144feef922d328:
  actual natural moments and the full affine pressure transport.
- NVR26 v1, 9076534d2c74641282dcd294fae3d4d1a6f0c625:
  the already proved affine-V sector and covariance-normalized
  ridge; no novelty for that sector is claimed here.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  unchanged full natural law, genuine product births, harmonic
  field, fidelity and ordinary work.
- SXC26 v2, a652cd34e48468a5a989627f56fd9ab212bf3261:
  exact compact-sender near-extreme source crossing and sink scope.

The parent requested this recorded probe after its preliminary
calculation. Sections 2--4 are a complete fixed-parameter potential
and current theorem. Section 5 is explicitly an admissible-optimizer
diagnostic identity, with its existence, conditional coercivity,
hidden-row covariance, commutator, and mixed-gradient obligations retained. No conclusion
about arbitrary Hilbert-space regularizations is drawn.

Version 2 preserves v1 and explicitly distinguishes actual L_Q from its
conditional output operator in the diagnostic Section 5. The reference-
penalty theorem and its currents are unchanged. The additional hidden-row
covariance is displayed before any normal-equation substitution.

Version 3 preserves v2 and qualifies Section 7's parked scaling remark:
unbounded gain is needed for the stated unspecified-constant argument,
not as a necessary condition for every quantitative contradiction.
