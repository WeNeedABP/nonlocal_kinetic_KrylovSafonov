# Independent audit of the scalar quadratic common-potential flow

Date: 2026-11-02. Auditor: /root.
Candidate: direct_quadratic_common_potential_flow_distortion.md, QFD1--6, blob 7ed997bb808ad0559b18d03b41f655728e5c0abc.
Status: CHECKED; NO_GAP_FOUND under the interval-wide kinetic derivative, curvature gap, attainment and buffered-flow hypotheses.

For q(v)=a_t+(b_t+a_x)v+(c_t/2+b_x)v^2+(c_x/2)v^3, the even central difference at 0 bounds |q2| by 2M/V^2. Subtracting twice the odd difference at half-radius from the odd difference at full radius leaves (3/2)q3 V^3, bounded by 6M. Thus |q_vv|<=28M/V^2 on the stated velocity interval.

Differentiation of D beta=2Bz+b gives D beta_x=b_x+c_x beta. Along X'=beta, D'=-c_t-c_x beta. Subtracting q_vv(beta)=c_t+2b_x+3c_x beta yields exactly D'=2D beta_x-q_vv. D is independent of z, so no jump term appears when the chosen center path jumps. Integration gives the stated logarithmic endpoint ratio and both scalar flow multipliers.

For interpolated center paths, the variational forcing is beta_z delta z with beta_z=2B/D. Variation of constants uses the already proved flow multiplier on each subinterval, so its constant is C_T, not a second uncontrolled exponential. Buffered interpolation and sufficient classical spatial regularity are necessary and are explicitly assumed. The estimates do not establish global attainment or prevent local paths from exiting.

The displayed logarithmic equation has the correct sign: T(-log U)=integral[1-U(v+w)/U(v)]K-h/U. A uniform collision/source bound throughout the quadratic velocity interval pays q, but a contact inequality at one velocity does not. Bounded log height and bounded quadratic coefficients with a fixed receiving buffer provide the stated sufficient local example.

For general F, differentiation of F_vv along the moving maximizer indeed produces F_vvv beta', with additional stochastic jump terms when beta jumps. Bounded general q does not bound q_vv. The note neither assumes away these debts nor promotes the conditional channel consequence to the full target.
