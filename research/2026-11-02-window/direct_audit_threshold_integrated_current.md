# Independent audit of the threshold-integrated normal current

Date: 2026-11-02. Auditor: `/root/direct_contact`.
Frozen source: `rank_threshold_integrated_normal_current.md`, blob
`a6df6797bf4dc522d7da34c4478637094c281c0f`.
Verdict: **NO_GAP_FOUND** in the new threshold integration and cone
algebra, conditional on the stated actual PPA/MEC pair lift, PWM
moments, and HBC Galilean-chart interfaces. The Borel graph-sublevel
restriction remains unpaid exactly as the source says.

## Threshold derivatives and finite mass

For v<v', let d=v'-v. The hinge secant is zero below v,
-(c-v)/d between the labels, and -1 above v'. Its derivative is
-1_(v<c<v')/d. The interpolant at zero is eta_c(v)-v s_eta;
its threshold derivative is therefore 0, v'/d, and 1 in those three
regions. These give TNC4--TNC5 with the asserted signs.

The revised source explicitly pays absence of diagonal pressure mass
by the actual transverse-meeting lift. This is essential: a diagonal
secant eta_c'(v) would have a threshold delta derivative. With that
premise, the integral in c of 1_(between)/d is one per pair, and the
integral of the middle B_c contribution is bounded by |v'|. The
constant upper-threshold contribution costs at most 2R per pair.
Thus the displayed first label moment and pair mass pay TNC6. No
unweighted integral of 1/|v-v'| is required.

The ordinary derivative terms are paid by their ordinary velocity
moment. The actual hinge source has joint integral equal to half the
quadratic mark budget. Fubini and distributional differentiation then
give

 div_(y,c)(partial_c K_c,-S)
   =partial_c(div_y K_c-S)=0.

After a smooth compact cutoff both its mass and its distributional
boundary have finite mass, so it is a finite normal current.

## Galilean transformation and signs

For F=partial_c K_c the differentiated MEC identities give
F.grad m=-M_c and F.grad t=J1_(u<c). Hence the y-derivative of
Theta applied to F has components

 J1_(u<c)+B_c-cM_c,
 J(u-c)1_(u<c)-M_c.

The threshold derivative of Theta is (m-1,-t,1); multiplication by
the vertical current -S adds ((1-m)S,tS,-S). Per pair,
B_c-cM_c equals 0 below the labels, (max(v,v')-c)/|v-v'| between
them, and 1 above them. It lies in [0,1], although it is not monotone
and has endpoint jumps. Therefore the pushed vector has signs
(+,-,-) when 0<m<1 and t<=0, exactly as TNC8 states.

The joint map is locally bi-Lipschitz under the supplied HBC bounds:
its inverse in y is uniformly Lipschitz on compact c-ranges, and
its c-dependence is locally Lipschitz because m,t are. Its Jacobian
factor is positive. Pushforward of the normal current and its sign
cone are consequently legitimate. Projection by the physical Minty
map gives the stated J1_(u<c)(1,u) horizontal component and -S
vertical component, by the differentiated MEC pushforward identity.

## Scope

The lower retained annular channel does give a positive hinge source
when the threshold is within half the channel's mark scale of the
ordinary velocity: the paired hinge remainder is then bounded below
on that annulus. This is an actual ordinary source statement.

Neither finite mass nor the fixed cone pays restriction to the Borel
set {c<u(y)}. Such a restriction could introduce an uncontrolled
boundary on a derivative-defined set. The note correctly does not
invoke finite perimeter, a normal trace, or strong divergence locality
there. Its conclusion is a genuine full threshold current with a
paid signed cone, together with that precise remaining obligation.
