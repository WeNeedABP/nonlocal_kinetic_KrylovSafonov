# A universal normal current after one velocity-threshold integration

Date: 2026-11-02. Author: /root/rank_source.
Status: new auxiliary current identity. The off-graph restriction remains
unpaid. This is a threshold current, not an unweighted endpoint current.

## TNC1. Scope and the integrated current

Use PPA/MEC's actual scalar bounded-jump whole-graph law with finite
first position moment and E sup|V|^6 finite. WCP/PWM pay the actual
pressure-pair lift lambda with base sigma<=1 and a first velocity-label
moment. No CIE contrast or unweighted crossing-count assumption is
used below. Thus the construction is available for arbitrary rows in
this stated auxiliary scope and every 0<sigma<2.

For the negative hinge eta_c(v)=(c-v)_+, let K_c(y) be MEC's current
and let

    S(y,c)=J(y) a_c(z(y)),
    a_c(t,m)=E[L(c-V)_+ | R_t=m]>=0.

The actual bounded-bracket source gives

    integral_R S(y,c) dc
       =J(y) E[(1/2)integral w^2 k_t(w)dw | R_t=m]. (TNC1)

In particular S is locally integrable in (y,c). MEC4 gives the joint
distributional identity div_y K_c=S. Define

    T(y,c)=(partial_c K_c(y), -S(y,c)).             (TNC2)

Then T is an ordinary locally L1 vector field in three dimensions and

    div_(y,c) T=0.                                 (TNC3)

After a compact cutoff this is a finite normal 1-current. The L1
payment, including the cancellation of small velocity gaps, is given
next; no finite unweighted pair count is being inserted silently.

## TNC2. The threshold derivative has an integrable pressure density

The lifted pair law gives zero mass to v=v'. Indeed its pushforward
through z, retaining both velocity labels, is WCP's actual transverse
meeting measure Lambda, which has no diagonal labels. The same fact
also follows directly from WCP's subquadratic small-speed removal.
Disintegration therefore gives lambda_y({v=v'})=0 for almost every y.
This premise matters: a hypothetical diagonal secant would differentiate
to a threshold atom and would not satisfy the L1 claim below.

For a pair v<v', write d=v'-v. At thresholds other than the endpoints,
the derivative of the hinge secant is

    partial_c s_(eta_c)(v,v')=-1_(v<c<v')/d.

The derivative of its affine interpolant at zero is

    B_c(v,v')=0                 if c<v,
              v'/d              if v<c<v',
              1                 if c>v'.           (TNC4)

Use the same symmetric formulas after ordering the endpoints. Put

    M_c(y)=integral 1_(min(v,v')<c<max(v,v'))
                                 /|v-v'| dlambda_y,
    B_c(y)=integral B_c(v,v') dlambda_y.

Then

    partial_c K_c
      =(J 1_(u<c)+B_c,
                         J u 1_(u<c)-M_c).         (TNC5)

For a compact threshold interval [-R,R],

    integral_(|c|<=R) M_c dc <=sigma,

    integral_(|c|<=R) |B_c|dc
           <=2R sigma+integral(|v|+|v'|)dlambda_y. (TNC6)

The length of each between-velocity interval cancels the inverse gap.
The ordinary part in TNC5 is integrable by the finite velocity moment.
The pressure-label first moment is paid by PWM. Consequently TNC5 is
locally L1 even if integral |v-v'|^(-1) dlambda is infinite. This is
the essential distinction from MEC6's conditional endpoint current.

The formulas can first be established with a compact threshold range,
smooth hinge approximations and a nonzero velocity-gap cutoff. TNC6
removes that cutoff by ordinary L1 convergence in threshold. TNC1
pays the joint source limit. Differentiating div_y K_c=S in the
threshold distribution then proves TNC3.

## TNC3. A velocity-dependent Galilean change puts the current in a cone

Choose the origin of physical time so the buffered interval has t<=0.
The mass coordinate remains 0<m<1. Define the joint chart change

    Theta(y,c)=(a+c(m-1), b-c t, c).                (TNC7)

For each fixed c, its y part is the usual Galilean Minty transition
F_c(y)=y+c(m,-t), followed by a constant translation (-c,0).
It is locally bi-Lipschitz on compact threshold ranges, with positive
Jacobian. The joint inverse is locally Lipschitz as well, since the
inverse Galilean charts have the same uniform Lipschitz bounds there.
Hence normal-current pushforward through Theta is legitimate.

The following sign calculation describes the pushed vector before
the positive Jacobian factor and change of variables. Define

    P_c(v,v')=0                  if c<min(v,v'),
                 (max(v,v')-c)/|v-v'|  if c is between,
                 1                  if c>max(v,v'),

and P_c(y)=integral P_c(v,v')dlambda_y. Thus 0<=P_c<=sigma.
This function has endpoint jumps; it is not asserted to be monotone
in c. The affine-interpolant identity gives P_c=B_c-c M_c.

Differentiate MEC5 in threshold. With F=partial_c K_c, this gives

    F dot grad m=-M_c,
    F dot grad t=J 1_(u<c).

Using also partial_c Theta=(m-1,-t,1), the pushed components are

    T^A =J 1_(u<c)+P_c+(1-m)S                 >=0,

    T^B =J(u-c)1_(u<c)-M_c+t S                <=0,

    T^c =-S                                  <=0. (TNC8)

Every sign follows from a positive ordinary or pair measure. Thus the
full divergence-free threshold current lies in one fixed octant after
this explicit change of variables. Equivalently, a fixed linear
rotation gives a positive-time current with a bounded propagation
cone. This sign statement retains the actual source; it is not a
calculation under a frozen coefficient row.

## TNC4. Physical projection and the unresolved graph restriction

For the map (y,c)->(G(y),c), the physical components of the current are

    DG partial_c K_c=J 1_(u<c)(1,u),
    T^c=-S.                                         (TNC9)

Thus its pushforward is the usual threshold-integrated transport
current together with the actual nonnegative hinge-source flux.
The finite lower annular channel makes S strictly positive, with a
uniform lower multiple of J, whenever |c-u| is smaller than half its
fixed mark scale. This is a real source statement.

On the ordinary region c<u, the first two physical components in
TNC9 vanish, while the source flux may be positive. A restriction of
T to that Borel sublevel region would be a natural object for an
injective-Minty/normal-kernel argument. But the present construction
does NOT prove that this restriction is normal, or that its new
boundary is confined to the ordinary graph. The derivative-defined
set {c<u(y)} has no paid finite-perimeter or trace property here.
Assigning arbitrary values of u on collapsed J=0 pressure would not
repair that missing step.

TNC removes two different obstacles from such a future argument:
there is a genuine finite full current, and its source/threshold
flux has a definite sign. It does not remove the remaining Borel
restriction obstruction. CCV also shows that a bounded cone and a
positive source, by themselves, do not imply strong divergence
locality on a vacuum set.

## Supporting arguments

- PPA, especially PPA14, and MEC1--6 in this window.
- WCP/PWM for the actual pair lift and label moments.
- HBC for the Galilean chart transition and its inverse bounds.
- CCV for the fixed-cone locality countertest.
