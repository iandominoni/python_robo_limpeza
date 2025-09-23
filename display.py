# class Display:
#     @staticmethod
#     def print_grid(env, agent_x, agent_y, file_path=None):
#         output = ""
#         for y in range(env.height):
#             row = ''
#             for x in range(env.width):
#                 if x == agent_x and y == agent_y:
#                     row += '🤖'
#                 elif env.grid[y][x]:
#                     row += '⬛'
#                 else:
#                     row += '⬜'
#             output += row + '\n'
#         output += '\n'

#         if file_path:
#             with open(file_path, 'a', encoding='utf-8') as f:
#                 f.write(output)
#         else:
#             print(output)
# # 